# Project rules — my-ai-assistant

- “Skills” in this project means the **Python modules/scripts** under `skills/` (index, retrieve, generate, chat) — not Cursor SKILL.md files.
- Prefer extending those modules over rewriting the pipeline.
- After knowledge/config chunk changes, run `python skills/index_documents.py`.
- Default generator is stub; only enable Ollama when the user asks and it is installed.
- No paid cloud LLM APIs by default.
- Keep deps workshop-light (`scikit-learn` / TF-IDF). Do not add torch, sentence-transformers, or Chroma unless the user explicitly wants a non-workshop stretch.
