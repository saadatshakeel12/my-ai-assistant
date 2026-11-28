"""Skill: interactive chat loop over the indexed knowledge base."""

from __future__ import annotations

from .config_loader import load_config
from .generate import generate_answer
from .indexing import load_index
from .retrieve import retrieve


def ask(question: str, index: dict | None = None, cfg: dict | None = None) -> str:
    cfg = cfg or load_config()
    index = index or load_index()
    hits = retrieve(question, index=index, top_k=int(cfg.get("top_k", 3)))
    header = "Top matches:\n" + "\n".join(
        f"  {score:.3f}  {chunk['chunk_id']}" for chunk, score in hits
    )
    answer = generate_answer(question, hits, cfg=cfg)
    return f"{header}\n\n{answer}"


def start_chat(cfg: dict | None = None) -> None:
    cfg = cfg or load_config()
    index = load_index()
    name = cfg.get("assistant_name", "Assistant")
    print(f"{name} is ready. Indexed {len(index['chunks'])} chunks from "
          f"{len(index['documents'])} docs.")
    print("Type a question (or 'quit' to exit).\n")

    while True:
        try:
            question = input("You: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nBye.")
            break
        if not question:
            continue
        if question.lower() in {"quit", "exit", "q"}:
            print("Bye.")
            break
        print()
        print(ask(question, index=index, cfg=cfg))
        print()
