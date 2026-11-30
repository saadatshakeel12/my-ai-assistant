"""Skill: index documents from knowledge/ into a local searchable store."""

from __future__ import annotations

import pickle
from pathlib import Path

import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer

from .config_loader import index_path, knowledge_dir, load_config
from .embeddings import (
    embed_texts_ollama,
    embedding_mode,
    embedding_model_name,
)


def load_documents(docs_dir: Path | None = None) -> list[dict]:
    docs_dir = docs_dir or knowledge_dir()
    documents = []
    for path in sorted(docs_dir.glob("*.txt")):
        documents.append(
            {
                "title": path.stem,
                "path": str(path),
                "text": path.read_text(encoding="utf-8"),
            }
        )
    return documents


def chunk_text(text: str, size: int, overlap: int) -> list[str]:
    if size <= 0:
        raise ValueError("chunk_size must be positive")
    if overlap < 0 or overlap >= size:
        raise ValueError("chunk_overlap must be >= 0 and < chunk_size")
    step = size - overlap
    chunks, start, n = [], 0, len(text)
    while start < n:
        piece = text[start : start + size].strip()
        if piece:
            chunks.append(piece)
        if start + size >= n:
            break
        start += step
    return chunks


def build_chunks(documents: list[dict], size: int, overlap: int) -> list[dict]:
    out = []
    for doc in documents:
        for i, piece in enumerate(chunk_text(doc["text"], size, overlap)):
            out.append(
                {
                    "title": doc["title"],
                    "chunk_id": f"{doc['title']}#{i}",
                    "text": piece,
                }
            )
    return out


def build_index(cfg: dict | None = None) -> dict:
    """Load docs → chunk → TF-IDF or Ollama embeddings. Returns an in-memory index."""
    cfg = cfg or load_config()
    documents = load_documents(knowledge_dir(cfg))
    if not documents:
        raise FileNotFoundError(
            f"No .txt files in {knowledge_dir(cfg)}. Add knowledge files first."
        )

    chunks = build_chunks(
        documents,
        size=int(cfg.get("chunk_size", 400)),
        overlap=int(cfg.get("chunk_overlap", 80)),
    )
    texts = [c["text"] for c in chunks]
    mode = embedding_mode(cfg)

    index: dict = {
        "documents": [{"title": d["title"], "path": d.get("path")} for d in documents],
        "chunks": chunks,
        "embedding_mode": mode,
        "config_snapshot": {
            "chunk_size": cfg.get("chunk_size"),
            "chunk_overlap": cfg.get("chunk_overlap"),
            "top_k": cfg.get("top_k"),
            "embedding": mode,
        },
    }

    if mode == "ollama":
        print(f"Embedding with Ollama model: {embedding_model_name(cfg)}")
        vectors = embed_texts_ollama(texts, cfg=cfg)
        matrix = np.asarray(vectors, dtype=np.float32)
        # L2-normalize for cosine via dot product
        norms = np.linalg.norm(matrix, axis=1, keepdims=True)
        norms[norms == 0] = 1.0
        matrix = matrix / norms
        index["embeddings"] = matrix
        index["config_snapshot"]["embedding_model"] = embedding_model_name(cfg)
    else:
        vectorizer = TfidfVectorizer(stop_words="english")
        matrix = vectorizer.fit_transform(texts)
        index["vectorizer"] = vectorizer
        index["matrix"] = matrix

    return index


def save_index(index: dict, path: Path | None = None) -> Path:
    path = path or index_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "wb") as f:
        pickle.dump(index, f)
    return path


def load_index(path: Path | None = None) -> dict:
    path = path or index_path()
    if not path.exists():
        raise FileNotFoundError(
            f"No index at {path}. Run: python skills/index_documents.py"
        )
    with open(path, "rb") as f:
        return pickle.load(f)
