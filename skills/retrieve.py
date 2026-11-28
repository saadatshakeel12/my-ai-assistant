"""Skill: retrieve top matching chunks for a question."""

from __future__ import annotations

from sklearn.metrics.pairwise import cosine_similarity

from .config_loader import load_config
from .indexing import load_index


def retrieve(
    question: str,
    index: dict | None = None,
    top_k: int | None = None,
) -> list[tuple[dict, float]]:
    cfg = load_config()
    index = index or load_index()
    top_k = int(top_k if top_k is not None else cfg.get("top_k", 3))

    chunks = index["chunks"]
    if not chunks:
        return []

    q = index["vectorizer"].transform([question])
    scores = cosine_similarity(q, index["matrix"]).flatten()
    idxs = scores.argsort()[::-1][:top_k]
    return [(chunks[i], float(scores[i])) for i in idxs]


def format_retrieved(retrieved: list[tuple[dict, float]]) -> str:
    lines = []
    for rank, (chunk, score) in enumerate(retrieved, 1):
        lines.append(f"[{rank}] {chunk['title']}  (score={score:.3f})")
        lines.append(chunk["text"].strip())
        lines.append("")
    return "\n".join(lines)
