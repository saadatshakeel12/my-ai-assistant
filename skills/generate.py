"""Skill: turn retrieved passages into an answer (stub or Ollama)."""

from __future__ import annotations

import json
import urllib.error
import urllib.request

from .config_loader import load_config, load_system_prompt


def generate_answer(
    question: str,
    retrieved: list[tuple[dict, float]],
    cfg: dict | None = None,
) -> str:
    cfg = cfg or load_config()
    system_prompt = load_system_prompt(cfg)
    mode = str(cfg.get("generator", "stub")).lower()

    if mode == "ollama":
        return _ollama(cfg, system_prompt, question, retrieved)
    return _stub(system_prompt, question, retrieved)


def _stub(system_prompt: str, question: str, retrieved) -> str:
    lines = [
        "=== Answer (stub — no LLM) ===",
        "",
        f"Question: {question}",
        "",
        "Retrieved context:",
        "",
    ]
    for rank, (chunk, score) in enumerate(retrieved, 1):
        lines.append(f"[{rank}] {chunk['title']} (score={score:.3f})")
        lines.append(chunk["text"].strip())
        lines.append("")
    lines.append(
        "A real model would answer using ONLY the context above, "
        "following the system prompt rules (including “I cannot find that…”)."
    )
    return "\n".join(lines)


def _ollama(cfg, system_prompt, question, retrieved) -> str:
    context = "\n\n".join(
        f"Source: {c['title']}\n{c['text']}" for c, _ in retrieved
    )
    prompt = (
        f"{system_prompt}\n\n"
        f"Context passages:\n{context}\n\n"
        f"Question: {question}\n"
    )
    payload = {
        "model": cfg.get("ollama_model", "llama3.2"),
        "prompt": prompt,
        "stream": False,
    }
    url = cfg.get("ollama_base_url", "http://localhost:11434").rstrip("/") + "/api/generate"
    req = urllib.request.Request(
        url,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=120) as resp:
            data = json.loads(resp.read().decode("utf-8"))
        return data.get("response", "").strip() or "(empty Ollama response)"
    except urllib.error.URLError as e:
        return (
            f"Ollama not reachable ({e}). Showing stub instead.\n\n"
            + _stub(system_prompt, question, retrieved)
        )
