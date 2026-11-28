from __future__ import annotations

from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent


def project_root() -> Path:
    return ROOT


def load_config() -> dict:
    with open(ROOT / "config.yaml", encoding="utf-8") as f:
        return yaml.safe_load(f)


def load_system_prompt(cfg: dict | None = None) -> str:
    cfg = cfg or load_config()
    path = ROOT / cfg["system_prompt_path"]
    text = path.read_text(encoding="utf-8")
    return (
        text.replace("{{assistant_name}}", str(cfg.get("assistant_name", "Assistant")))
        .replace("{{audience}}", str(cfg.get("audience", "users")))
    )


def knowledge_dir(cfg: dict | None = None) -> Path:
    cfg = cfg or load_config()
    return ROOT / cfg.get("knowledge_dir", "knowledge")


def index_path() -> Path:
    return ROOT / "data" / "index.pkl"
