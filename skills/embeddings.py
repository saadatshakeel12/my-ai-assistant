"""Local embedding helpers: TF-IDF (default) or Ollama neural embeddings."""

from __future__ import annotations

import json
import urllib.error
import urllib.request

from .config_loader import load_config


def embedding_mode(cfg: dict | None = None) -> str:
    cfg = cfg or load_config()
    mode = str(cfg.get("embedding", "tfidf")).strip().lower()
    if mode in {"ollama", "neural", "dense"}:
        return "ollama"
    return "tfidf"


def embedding_model_name(cfg: dict | None = None) -> str:
    cfg = cfg or load_config()
    return str(cfg.get("embedding_model", "nomic-embed-text"))


def ollama_base_url(cfg: dict | None = None) -> str:
    cfg = cfg or load_config()
    return str(cfg.get("ollama_base_url", "http://localhost:11434")).rstrip("/")


def embed_texts_ollama(texts: list[str], cfg: dict | None = None) -> list[list[float]]:
    """Embed texts with a local Ollama embedding model (neural / semantic)."""
    cfg = cfg or load_config()
    model = embedding_model_name(cfg)
    base = ollama_base_url(cfg)
    out: list[list[float]] = []

    for i, text in enumerate(texts):
        vec = _embed_one(base, model, text)
        out.append(vec)
        if len(texts) > 4 and (i == 0 or (i + 1) % 5 == 0 or i + 1 == len(texts)):
            print(f"  Embedded {i + 1}/{len(texts)} chunks…")
    return out


def embed_query_ollama(text: str, cfg: dict | None = None) -> list[float]:
    cfg = cfg or load_config()
    return _embed_one(ollama_base_url(cfg), embedding_model_name(cfg), text)


def _embed_one(base: str, model: str, text: str) -> list[float]:
    # Prefer current /api/embed; fall back to legacy /api/embeddings
    errors: list[str] = []
    for path, payload in (
        ("/api/embed", {"model": model, "input": text}),
        ("/api/embeddings", {"model": model, "prompt": text}),
    ):
        try:
            data = _post_json(base + path, payload)
        except urllib.error.URLError as e:
            errors.append(f"{path}: {e}")
            continue
        except RuntimeError as e:
            errors.append(f"{path}: {e}")
            continue

        if "embeddings" in data and data["embeddings"]:
            return list(data["embeddings"][0])
        if "embedding" in data and data["embedding"]:
            return list(data["embedding"])
        errors.append(f"{path}: unexpected response keys {list(data)}")

    hint = (
        f"Ollama embedding failed for model '{model}'. "
        f"Is Ollama running? Try: ollama pull {model}\n"
        + "\n".join(errors)
    )
    raise RuntimeError(hint)


def _post_json(url: str, payload: dict) -> dict:
    req = urllib.request.Request(
        url,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=120) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        body = e.read().decode("utf-8", errors="replace")
        raise RuntimeError(f"HTTP {e.code}: {body}") from e
