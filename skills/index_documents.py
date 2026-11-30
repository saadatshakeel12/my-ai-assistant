#!/usr/bin/env python3
"""CLI skill: build/search index from knowledge/*.txt

Usage (from my-ai-assistant folder):
    python skills/index_documents.py
"""

from __future__ import annotations

import sys
from pathlib import Path

# Allow `python skills/index_documents.py` from project root
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from skills.config_loader import load_config  # noqa: E402
from skills.indexing import build_index, save_index  # noqa: E402


def main() -> None:
    cfg = load_config()
    index = build_index(cfg)
    path = save_index(index)
    mode = index.get("embedding_mode", "tfidf")
    print("Indexed successfully.")
    print(f"  Embedding: {mode}")
    if mode == "ollama":
        print(f"  Model:     {index.get('config_snapshot', {}).get('embedding_model')}")
    print(f"  Documents: {len(index['documents'])}")
    for d in index["documents"]:
        print(f"    - {d['title']}")
    print(f"  Chunks:    {len(index['chunks'])}")
    print(f"  Saved to:  {path}")
    print("\nNext: python skills/start_chat.py")


if __name__ == "__main__":
    main()
