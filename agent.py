"""A grounded RAG agent with two hard rules baked into its 'instruction':

1. Every claim must carry an inline citation like ``[source: 1001]``.
2. If retrieval does not surface relevant context, refuse to answer
   instead of falling back to general knowledge.

The generator is extractive (it quotes the most relevant sentence from each
cited document), which keeps the demo deterministic and offline. Swapping in
an LLM generator would not change the agent contract or the eval harness.
"""

import re
from dataclasses import dataclass, field

STOPWORDS = {
    "a", "an", "the", "is", "are", "was", "were", "do", "does", "did",
    "how", "what", "which", "who", "when", "where", "why", "can", "i",
    "in", "on", "of", "to", "for", "with", "and", "or", "my", "it",
    "this", "that", "you", "your", "use", "using", "work", "works",
    "should", "python",
}

REFUSAL = (
    "I can't answer that based on the available documents. "
    "The knowledge base does not contain relevant context for this question."
)


@dataclass
class Answer:
    text: str
    citations: list = field(default_factory=list)
    refused: bool = False


def _tokens(text):
    return {w for w in re.findall(r"[a-z0-9_@.()|-]+", text.lower())} - STOPWORDS


def split_sentences(text):
    return [s.strip() for s in re.split(r"(?<=[.!?])\s+", text) if s.strip()]


def best_sentence(doc, query):
    """Pick the document sentence with the highest term overlap vs the query."""
    q = _tokens(query)
    best, best_score = None, -1
    for sent in split_sentences(doc["text"]):
        score = len(q & _tokens(sent))
        if score > best_score:
            best, best_score = sent, score
    return best


class RagAgent:
    def __init__(self, retriever, threshold=0.12, top_k=3, max_sources=2):
        self.retriever = retriever
        self.threshold = threshold
        self.top_k = top_k
        self.max_sources = max_sources

    def answer(self, query):
        hits = self.retriever.retrieve(query, k=self.top_k)
        relevant = [(d, s) for d, s in hits if s >= self.threshold]

        # Rule 2: refuse when the corpus has nothing relevant.
        if not relevant:
            return Answer(text=REFUSAL, refused=True)

        # Rule 1: compose an answer where every sentence is grounded in a
        # retrieved document and cites its source ID inline.
        parts, citations = [], []
        for doc, _score in relevant[: self.max_sources]:
            sent = best_sentence(doc, query)
            parts.append(f"{sent} [source: {doc['id']}]")
            citations.append(doc["id"])
        return Answer(text=" ".join(parts), citations=citations)


CITATION_RE = re.compile(r"\[source:\s*(\d+)\]")


def extract_citations(text):
    """Parse inline citations out of an answer."""
    return [int(m) for m in CITATION_RE.findall(text)]
