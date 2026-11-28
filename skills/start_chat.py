#!/usr/bin/env python3
"""CLI skill: start an interactive chat over the indexed docs

Usage (from my-ai-assistant folder):
    python skills/index_documents.py   # once after changing knowledge/
    python skills/start_chat.py
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from skills.chat import start_chat  # noqa: E402
from skills.config_loader import load_config  # noqa: E402


def main() -> None:
    try:
        start_chat(load_config())
    except FileNotFoundError as e:
        print(e)
        print("Run this first: python skills/index_documents.py")
        sys.exit(1)


if __name__ == "__main__":
    main()
