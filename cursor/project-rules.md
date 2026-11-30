# Project rules — my-ai-assistant

- “Skills” in this project means the **Python modules/scripts** under `skills/` (index, retrieve, generate, chat) — not Cursor SKILL.md files.
- Prefer extending those modules over rewriting the pipeline.
- After knowledge/config chunk changes, run `python skills/index_documents.py`.
- Default generator is stub; only enable Ollama when the user asks and it is installed.
- No paid cloud LLM APIs by default.
- Keep deps workshop-light. Default retrieval is TF-IDF; optional neural embeddings use local Ollama (`embedding: ollama`, model like `nomic-embed-text`) — not torch/sentence-transformers/Chroma unless explicitly requested.
- After changing `embedding` / `embedding_model`, re-run `python skills/index_documents.py`.
