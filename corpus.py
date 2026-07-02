"""A small synthetic knowledge corpus (Python fundamentals).

Each document has a stable source ID so the agent can attach inline
citations like ``[source: 1001]`` and the eval harness can verify them.
"""

CORPUS = [
    {
        "id": 1001,
        "title": "Merging dictionaries",
        "text": (
            "You can merge two dictionaries with the | operator, for example "
            "merged = first | second. "
            "The update() method also merges dictionaries, but it modifies the "
            "left dictionary in place, as in first.update(second). "
            "When the two dictionaries share a key, the value from the "
            "right-hand dictionary wins the merge."
        ),
    },
    {
        "id": 1002,
        "title": "List comprehensions",
        "text": (
            "A list comprehension builds a new list in a single expression, "
            "for example squares = [x * x for x in range(10)]. "
            "A list comprehension materializes every element in memory "
            "immediately, which can be expensive for large datasets. "
            "You can add an if clause to a list comprehension to filter "
            "elements while building the list."
        ),
    },
    {
        "id": 1003,
        "title": "Generators and yield",
        "text": (
            "A generator function uses the yield keyword to produce values "
            "lazily, one at a time. "
            "Because a generator yields values on demand, it keeps memory "
            "usage flat even for very large datasets. "
            "A generator expression looks like a comprehension with "
            "parentheses, for example (x * x for x in range(10))."
        ),
    },
    {
        "id": 1004,
        "title": "Virtual environments",
        "text": (
            "Create a virtual environment with python -m venv .venv to "
            "isolate project dependencies. "
            "Activate the virtual environment before installing packages so "
            "pip installs into the isolated environment. "
            "Each virtual environment keeps its own site-packages, so "
            "projects cannot clash over package versions."
        ),
    },
    {
        "id": 1005,
        "title": "Decorators",
        "text": (
            "A decorator is a function that takes another function and "
            "returns a wrapped version of it. "
            "You apply a decorator with the @ syntax directly above the "
            "function definition. "
            "Decorators are commonly used for logging, caching, and access "
            "control without changing the wrapped function's body."
        ),
    },
    {
        "id": 1006,
        "title": "Exception handling",
        "text": (
            "Use a try block with an except clause to handle exceptions "
            "instead of letting them crash the program. "
            "Catch the most specific exception type you can, for example "
            "except ValueError rather than a bare except. "
            "The finally clause of a try statement always runs, which makes "
            "it the natural place for cleanup code."
        ),
    },
    {
        "id": 1007,
        "title": "f-strings",
        "text": (
            "An f-string is a string literal prefixed with f that embeds "
            "expressions in curly braces, for example print(f\"total is "
            "{count}\"). "
            "Inside an f-string you can call functions and apply format "
            "specifiers such as {price:.2f}. "
            "f-strings are evaluated at runtime and are usually the fastest "
            "way to format strings in Python."
        ),
    },
    {
        "id": 1008,
        "title": "Dataclasses",
        "text": (
            "The @dataclass decorator from the dataclasses module generates "
            "__init__, __repr__, and __eq__ for a class automatically. "
            "Each field of a dataclass is declared with a class-level type "
            "annotation, for example name: str. "
            "Use field(default_factory=list) in a dataclass to give a field "
            "a fresh mutable default."
        ),
    },
    {
        "id": 1009,
        "title": "The GIL and threading",
        "text": (
            "The global interpreter lock, or GIL, allows only one thread to "
            "execute Python bytecode at a time. "
            "Because of the GIL, threading does not speed up CPU-bound work "
            "in pure Python. "
            "Threading is still useful for I/O-bound work such as network "
            "calls, where threads spend most of their time waiting."
        ),
    },
    {
        "id": 1010,
        "title": "Multiprocessing",
        "text": (
            "The multiprocessing module runs work in separate processes, "
            "each with its own interpreter and memory space. "
            "For CPU-bound work, multiprocessing achieves real parallelism "
            "because each process has its own GIL. "
            "A multiprocessing Pool distributes tasks across worker "
            "processes with map or apply_async."
        ),
    },
    {
        "id": 1011,
        "title": "Context managers",
        "text": (
            "The with statement runs a context manager, which guarantees "
            "setup and cleanup around a block of code. "
            "Opening files with the with statement closes the file "
            "automatically, even if an exception is raised inside the block. "
            "You can write your own context manager with the "
            "contextlib.contextmanager decorator and a single yield."
        ),
    },
    {
        "id": 1012,
        "title": "Type hints",
        "text": (
            "Type hints annotate function signatures and variables, for "
            "example def greet(name: str) -> str. "
            "Type hints are not enforced at runtime; tools like mypy check "
            "them statically. "
            "Type hints make refactoring safer and serve as machine-checked "
            "documentation for your code."
        ),
    },
]


def get_doc(doc_id):
    """Look up a document by its source ID, or return None."""
    for doc in CORPUS:
        if doc["id"] == doc_id:
            return doc
    return None
