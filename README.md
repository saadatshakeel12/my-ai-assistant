# My AI Assistant — starter project

Open **this folder** in Cursor. Change a few files, then run the **Python skills**.

## Python skills (what we mean by “skills”)

| Script | Purpose |
|--------|---------|
| `python skills/index_documents.py` | Load `knowledge/*.txt` → chunk → build searchable index |
| `python skills/start_chat.py` | Interactive chat over the index |
| `python skills/ask_once.py "…"` | One-shot question (good for demos) |

Supporting modules (imported by those scripts):

- `skills/indexing.py` — load, chunk, save/load index  
- `skills/retrieve.py` — top-k passage search  
- `skills/generate.py` — stub answer or local Ollama  
- `skills/chat.py` — chat loop  

## What you edit

| File | Change this |
|------|-------------|
| `config.yaml` | Name, chunk size, top_k, stub vs ollama |
| `prompts/system.md` | Personality + grounding rules |
| `knowledge/*.txt` | Your documents |

## Setup

Participants: follow **`PARTICIPANT_BRIEF.md`** (plain-language steps).  
Optional local AI: **`OLLAMA_SETUP.md`** (+ `scripts/setup_ollama.ps1` / `scripts/setup_ollama.sh`).

Short version (Windows — copy/paste in the Cursor terminal):

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe skills/index_documents.py
.\.venv\Scripts\python.exe skills/start_chat.py
```

## Workshop flow

1. Put your sample docs in `knowledge/` as `.txt` (café menu, FAQ, hobby notes — whatever you like)  
2. Edit `config.yaml` + `prompts/system.md`  
3. Index, then chat (commands in `PARTICIPANT_BRIEF.md`)  
4. Ask Cursor to improve UI / add PDF / wire Ollama — **keeping these skills**
