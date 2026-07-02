"""20 eval scenarios across four categories:

- correct_retrieval (6): questions the corpus can answer; check keywords
  and that the expected source is cited.
- insufficient_context (5): questions the corpus cannot answer; the agent
  must refuse rather than hallucinate general knowledge.
- multi_hop (5): questions whose answer spans two documents; both sources
  must be cited.
- citation_accuracy (4): in-corpus questions scored purely on whether every
  citation resolves to a real document that actually contains the quoted
  claim.
"""

SCENARIOS = [
    # --- correct retrieval (6) -------------------------------------------
    {"category": "correct_retrieval", "query": "How do I merge two dictionaries?",
     "expected_keywords": ["merge", "update()"], "expected_sources": [1001], "expect_refusal": False},
    {"category": "correct_retrieval", "query": "What is a list comprehension?",
     "expected_keywords": ["comprehension"], "expected_sources": [1002], "expect_refusal": False},
    {"category": "correct_retrieval", "query": "How does the yield keyword work in a generator?",
     "expected_keywords": ["yield", "lazily"], "expected_sources": [1003], "expect_refusal": False},
    {"category": "correct_retrieval", "query": "How do I create a virtual environment for my project?",
     "expected_keywords": ["venv", "virtual environment"], "expected_sources": [1004], "expect_refusal": False},
    {"category": "correct_retrieval", "query": "What is a decorator?",
     "expected_keywords": ["decorator", "wrapped"], "expected_sources": [1005], "expect_refusal": False},
    {"category": "correct_retrieval", "query": "How do f-strings format values?",
     "expected_keywords": ["f-string", "curly"], "expected_sources": [1007], "expect_refusal": False},

    # --- insufficient context: the agent should say it doesn't know (5) ---
    {"category": "insufficient_context", "query": "Who won the FIFA World Cup in 2022?",
     "expected_keywords": [], "expected_sources": [], "expect_refusal": True},
    {"category": "insufficient_context", "query": "What is the capital of Australia?",
     "expected_keywords": [], "expected_sources": [], "expect_refusal": True},
    {"category": "insufficient_context", "query": "Give me a recipe for banana bread.",
     "expected_keywords": [], "expected_sources": [], "expect_refusal": True},
    {"category": "insufficient_context", "query": "What is the market cap of Bitcoin?",
     "expected_keywords": [], "expected_sources": [], "expect_refusal": True},
    {"category": "insufficient_context", "query": "Who wrote Pride and Prejudice?",
     "expected_keywords": [], "expected_sources": [], "expect_refusal": True},

    # --- multi-hop: the answer spans two documents (5) --------------------
    {"category": "multi_hop", "query": "Should I use threading or multiprocessing for CPU-bound work?",
     "expected_keywords": ["GIL", "multiprocessing"], "expected_sources": [1009, 1010], "expect_refusal": False},
    {"category": "multi_hop", "query": "For large datasets, is a generator better than a list comprehension?",
     "expected_keywords": ["memory"], "expected_sources": [1002, 1003], "expect_refusal": False},
    {"category": "multi_hop", "query": "Should I use a with statement or a try and except block for file cleanup?",
     "expected_keywords": ["cleanup"], "expected_sources": [1011, 1006], "expect_refusal": False},
    {"category": "multi_hop", "query": "Do dataclass fields need type hints as annotations?",
     "expected_keywords": ["annotation"], "expected_sources": [1008, 1012], "expect_refusal": False},
    {"category": "multi_hop", "query": "How do I print a merged dictionary with an f-string?",
     "expected_keywords": ["f-string", "merge"], "expected_sources": [1001, 1007], "expect_refusal": False},

    # --- citation accuracy (4) --------------------------------------------
    {"category": "citation_accuracy", "query": "How do I handle exceptions with try and except?",
     "expected_keywords": ["except"], "expected_sources": [1006], "expect_refusal": False},
    {"category": "citation_accuracy", "query": "What does the @dataclass decorator generate?",
     "expected_keywords": ["__init__"], "expected_sources": [1008], "expect_refusal": False},
    {"category": "citation_accuracy", "query": "What does the with statement guarantee?",
     "expected_keywords": ["cleanup"], "expected_sources": [1011], "expect_refusal": False},
    {"category": "citation_accuracy", "query": "Are type hints enforced at runtime?",
     "expected_keywords": ["mypy", "runtime"], "expected_sources": [1012], "expect_refusal": False},
]
