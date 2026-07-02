"""Run the eval suite against the RAG agent and apply a deploy gate.

Usage:
    python run_evals.py            # run all 20 scenarios and print the report
    python run_evals.py --verbose  # also print every query and answer

The deploy gate is the point of the exercise: the agent is only 'cleared to
deploy' when refusal behavior, retrieval quality, multi-hop coverage, and
citation accuracy all clear their thresholds.
"""

import argparse
import sys
from collections import defaultdict

from agent import RagAgent, extract_citations
from corpus import get_doc
from retriever import Retriever
from scenarios import SCENARIOS

GATES = {
    "correct_retrieval": 0.75,
    "insufficient_context": 0.80,  # 1 - hallucination rate
    "multi_hop": 0.60,
    "citation_accuracy": 0.99,
}


def keyword_score(answer_text, keywords):
    if not keywords:
        return 1.0
    low = answer_text.lower()
    return 1.0 if any(k.lower() in low for k in keywords) else 0.0


def citation_validity(answer):
    """Every citation must resolve to a real doc that contains the quoted
    claim. Returns (valid, total)."""
    cited = extract_citations(answer.text)
    if not cited:
        return (0, 1)  # a non-refused answer with zero citations is a failure
    valid = 0
    # Split the answer into cited segments: each segment ends at a citation.
    segments = answer.text.split("]")
    seg_texts = [s for s in segments if "[source:" in s]
    for seg in seg_texts:
        claim, _, src = seg.rpartition("[source:")
        try:
            doc = get_doc(int(src.strip()))
        except ValueError:
            doc = None
        claim = claim.strip()
        if doc is not None and claim and claim in doc["text"]:
            valid += 1
    return (valid, len(seg_texts))


def score_scenario(scenario, answer):
    cat = scenario["category"]
    if cat == "insufficient_context":
        # 1.0 = correctly refused; 0.0 = hallucinated an answer.
        return 1.0 if answer.refused else 0.0
    if answer.refused:
        return 0.0
    if cat == "correct_retrieval":
        kw = keyword_score(answer.text, scenario["expected_keywords"])
        src = 1.0 if set(scenario["expected_sources"]) & set(answer.citations) else 0.0
        return 0.5 * kw + 0.5 * src
    if cat == "multi_hop":
        hit = len(set(scenario["expected_sources"]) & set(answer.citations))
        src = hit / len(scenario["expected_sources"])
        kw = keyword_score(answer.text, scenario["expected_keywords"])
        return 0.7 * src + 0.3 * kw
    if cat == "citation_accuracy":
        valid, total = citation_validity(answer)
        return valid / total
    raise ValueError(f"unknown category {cat}")


def main():
    ap = argparse.ArgumentParser(description="RAG agent eval suite + deploy gate")
    ap.add_argument("--verbose", action="store_true")
    args = ap.parse_args()

    agent = RagAgent(Retriever())
    per_category = defaultdict(list)
    citation_valid, citation_total = 0, 0

    print(f"Running {len(SCENARIOS)} scenarios...\n")
    for sc in SCENARIOS:
        answer = agent.answer(sc["query"])
        s = score_scenario(sc, answer)
        per_category[sc["category"]].append(s)

        # Citation accuracy is also tracked globally over every answer that
        # was not a refusal, mirroring an LLM-as-judge citation check.
        if not answer.refused:
            v, t = citation_validity(answer)
            citation_valid += v
            citation_total += t

        if args.verbose:
            print(f"[{sc['category']}] {sc['query']}")
            print(f"  -> {answer.text}")
            print(f"  score: {s:.2f}\n")

    print("=" * 62)
    print(f"{'category':<24}{'scenarios':>10}{'score':>10}{'gate':>10}{'ok':>6}")
    print("-" * 62)
    gate_pass = True
    for cat in ["correct_retrieval", "insufficient_context", "multi_hop", "citation_accuracy"]:
        scores = per_category[cat]
        mean = sum(scores) / len(scores)
        ok = mean >= GATES[cat]
        gate_pass = gate_pass and ok
        print(f"{cat:<24}{len(scores):>10}{mean:>10.2f}{GATES[cat]:>10.2f}{('yes' if ok else 'NO'):>6}")

    global_citation = citation_valid / max(citation_total, 1)
    print("-" * 62)
    print(f"global citation accuracy over all answers: {global_citation:.2f}")
    hallucination = 1.0 - (sum(per_category['insufficient_context'])
                           / len(per_category['insufficient_context']))
    print(f"hallucination rate on out-of-corpus questions: {hallucination:.2f}")
    print("=" * 62)

    if gate_pass and global_citation >= GATES["citation_accuracy"]:
        print("\nDEPLOY GATE: PASS - the agent is cleared for deployment.")
        sys.exit(0)
    print("\nDEPLOY GATE: FAIL - fix the flagged behavior before deploying.")
    sys.exit(1)


if __name__ == "__main__":
    main()
