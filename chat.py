"""Interactive smoke test for the agent (the local dev-server step of the
lifecycle, minus the browser).

Usage:
    python chat.py                          # REPL
    python chat.py "How do I merge two dictionaries?"
"""

import sys

from agent import RagAgent
from retriever import Retriever


def main():
    agent = RagAgent(Retriever())
    if len(sys.argv) > 1:
        print(agent.answer(" ".join(sys.argv[1:])).text)
        return

    print("RAG agent smoke test. Ask about Python fundamentals. Ctrl+C to quit.")
    while True:
        try:
            query = input("\nyou> ").strip()
        except (EOFError, KeyboardInterrupt):
            print()
            break
        if not query:
            continue
        answer = agent.answer(query)
        print(f"agent> {answer.text}")


if __name__ == "__main__":
    main()
