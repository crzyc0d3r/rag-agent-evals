# rag-agent-evals

A fully local, dependency-light demo of the **eval-before-deploy lifecycle
for a RAG agent**: a grounded question-answering agent with mandatory inline
citations and refusal behavior, a 20-scenario eval suite across four
categories, and a deploy gate that only clears the agent when every category
passes its threshold.

## What it does and why

Most agent tutorials stop at "it answered my question in the chat UI". The
step that actually separates production agent work from vibe coding is the
eval loop: generating targeted test scenarios, scoring the agent against
them, and gating deployment on the results. (Industry surveys keep finding
that far more teams have observability than have evals.)

This repo implements that lifecycle end to end on a tiny corpus of Python
documentation, entirely offline and deterministic:

1. **Agent contract** — every claim must carry an inline `[source: 1001]`
   citation, and when retrieval finds nothing relevant the agent must refuse
   instead of falling back to general knowledge.
2. **Smoke test** — an interactive chat to verify citations work
   ("How do I merge two dictionaries?") and refusals work
   ("Who won the FIFA World Cup in 2022?").
3. **Eval suite** — 20 scenarios in four categories:
   - *correct retrieval* (6): can it find and cite the right document?
   - *insufficient context* (5): does it say "I don't know" off-corpus?
   - *multi-hop* (5): does it combine and cite **two** documents?
   - *citation accuracy* (4 + a global check): does every citation resolve
     to a real document that actually contains the quoted claim?
4. **Deploy gate** — exits non-zero unless all categories clear their
   thresholds, so it can sit directly in CI.

The generator is extractive (it quotes the best-matching sentence from each
cited document), which keeps the demo reproducible with no API keys. The
same harness works unchanged if you swap in an LLM generator.

This mirrors, at toy scale, the workflow that Google's agent tooling
automates for [ADK](https://github.com/google/adk-python) agents (scaffold →
local test → eval suite → deploy); see also the
[ADK docs](https://google.github.io/adk-docs/) and its evaluation module.

## Code map

| File | Responsibility |
|---|---|
| `corpus.py` | 12 synthetic documentation entries, each with a stable source ID; `get_doc()` lookup used by the citation verifier. |
| `retriever.py` | TF-IDF + cosine retriever (stand-in for a vector-search datastore). |
| `agent.py` | The RAG agent: retrieve → filter by relevance threshold → refuse or compose a citation-bearing extractive answer; citation parsing helpers. |
| `scenarios.py` | The 20 eval scenarios with expected keywords, expected sources, and refusal flags. |
| `run_evals.py` | Eval harness: per-category scoring, global citation-accuracy and hallucination metrics, report table, deploy gate (exit code). |
| `chat.py` | Interactive smoke test (the "local dev server" step, minus the browser). |

## Architecture

```mermaid
flowchart LR
    Q[User query] --> R[TF-IDF retriever]
    C[(Corpus with<br/>source IDs)] --> R
    R -->|scores >= threshold| G[Grounded answer<br/>with inline citations]
    R -->|nothing relevant| REF[Refusal]
    subgraph Eval loop
        S[20 scenarios<br/>4 categories] --> H[Eval harness]
        G --> H
        REF --> H
        H --> D{Deploy gate}
    end
    D -->|all thresholds pass| OK[exit 0: cleared to deploy]
    D -->|any category fails| NO[exit 1: fix before deploying]
```

## Run it

```bash
pip install -r requirements.txt

# smoke test
python chat.py "How do I merge two dictionaries?"
python chat.py "Who won the FIFA World Cup in 2022?"   # should refuse

# full eval suite + deploy gate
python run_evals.py --verbose
echo $?   # 0 = cleared to deploy, 1 = blocked
```

## Extending

- Swap `retriever.py` for a real vector store and `agent.py`'s extractive
  generator for an LLM call; the scenarios and gate logic stay the same.
- Tighten the gate by raising thresholds in `run_evals.py` (`GATES`).
- Add scenarios: each one is a small dict in `scenarios.py`.
