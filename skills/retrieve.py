"""Skill: retrieve top matching chunks for a question."""

from __future__ import annotations

import numpy as np
from sklearn.metrics.pairwise import cosine_similarity

from .config_loader import load_config
from .embeddings import embed_query_ollama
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

    mode = str(index.get("embedding_mode") or cfg.get("embedding", "tfidf")).lower()
    if mode == "ollama":
        return _retrieve_ollama(question, index, top_k, cfg)
    return _retrieve_tfidf(question, index, top_k)


def _retrieve_tfidf(question: str, index: dict, top_k: int) -> list[tuple[dict, float]]:
    q = index["vectorizer"].transform([question])
    scores = cosine_similarity(q, index["matrix"]).flatten()
    idxs = scores.argsort()[::-1][:top_k]
    chunks = index["chunks"]
    return [(chunks[i], float(scores[i])) for i in idxs]


def _retrieve_ollama(
    question: str,
    index: dict,
    top_k: int,
    cfg: dict,
) -> list[tuple[dict, float]]:
    matrix = np.asarray(index["embeddings"], dtype=np.float32)
    q = np.asarray(embed_query_ollama(question, cfg=cfg), dtype=np.float32)
    q_norm = np.linalg.norm(q)
    if q_norm == 0:
        return []
    q = q / q_norm
    scores = matrix @ q
    idxs = scores.argsort()[::-1][:top_k]
    chunks = index["chunks"]
    return [(chunks[i], float(scores[i])) for i in idxs]


def format_retrieved(retrieved: list[tuple[dict, float]]) -> str:
    lines = []
    for rank, (chunk, score) in enumerate(retrieved, 1):
        lines.append(f"[{rank}] {chunk['title']}  (score={score:.3f})")
        lines.append(chunk["text"].strip())
        lines.append("")
    return "\n".join(lines)
