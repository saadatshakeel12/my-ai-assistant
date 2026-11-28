#!/usr/bin/env python3
"""CLI skill: ask one question (good for demos / Cursor agent checks)

Usage:
    python skills/ask_once.py "What is the return window?"
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from skills.chat import ask  # noqa: E402


def main() -> None:
    question = " ".join(sys.argv[1:]).strip() or "What is the return window for online orders?"
    try:
        print(ask(question))
    except FileNotFoundError as e:
        print(e)
        print("Run this first: python skills/index_documents.py")
        sys.exit(1)


if __name__ == "__main__":
    main()
