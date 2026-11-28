#!/usr/bin/env python3
"""Thin entrypoint — prefers the Python skills package.

Prefer for the workshop:
    python skills/index_documents.py
    python skills/start_chat.py
    python skills/ask_once.py "Your question"
"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from skills.chat import ask  # noqa: E402
from skills.config_loader import load_config  # noqa: E402
from skills.indexing import build_index, save_index  # noqa: E402


def main() -> None:
    cfg = load_config()
    # Rebuild index each run so beginners don't forget the index step during demos
    index = build_index(cfg)
    save_index(index)
    question = " ".join(sys.argv[1:]).strip() or "What is the return window for online orders?"
    print(ask(question, index=index, cfg=cfg))


if __name__ == "__main__":
    main()
