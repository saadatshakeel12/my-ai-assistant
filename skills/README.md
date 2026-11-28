# Python skills

Runnable helpers for the assistant:

```bash
python skills/index_documents.py   # build index from knowledge/
python skills/start_chat.py        # interactive chat
python skills/ask_once.py "…"      # single question
```

Library modules used by those CLIs:

| Module | Job |
|--------|-----|
| `indexing.py` | Load docs, chunk, TF-IDF index, save/load |
| `retrieve.py` | Top-k similarity search |
| `generate.py` | Stub or Ollama answer |
| `chat.py` | `ask()` + interactive loop |
| `config_loader.py` | Read `config.yaml` + system prompt |
