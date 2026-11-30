# Optional: install Ollama (for real answers + neural embeddings)

You do **not** need this for the basic workshop.  
The basic path uses `embedding: tfidf` and `generator: stub`.

Use this file only if you want:
- **Neural embeddings** (better meaning search), and/or  
- **Real chat answers** from a local AI model  

Everything stays on your computer.

---

## What you will download

| Item | What it is | Approx. size |
|------|------------|--------------|
| **Ollama** | App that runs AI models locally | installer ~hundreds of MB |
| **`nomic-embed-text`** | Embedding model (search fingerprints) | ~274 MB |
| **`llama3.2`** | Chat model (writes answers) | ~2 GB |

Wi‑Fi and disk space help. Do this **before** the workshop if possible.

---

## Step 1 — Install Ollama

1. Open: [https://ollama.com/download](https://ollama.com/download)
2. Download for your system (Windows / Mac / Linux)
3. Install and open Ollama (it should keep running in the background)

---

## Step 2 — Download the models

Open a terminal (PowerShell, Terminal, or Cursor terminal) and run:

### Windows

```powershell
ollama pull nomic-embed-text
ollama pull llama3.2
```

If `ollama` is not recognized, try the full path:

```powershell
& "$env:LOCALAPPDATA\Programs\Ollama\ollama.exe" pull nomic-embed-text
& "$env:LOCALAPPDATA\Programs\Ollama\ollama.exe" pull llama3.2
```

Or run the helper script from this project:

```powershell
.\scripts\setup_ollama.ps1
```

### Mac / Linux

```bash
ollama pull nomic-embed-text
ollama pull llama3.2
chmod +x scripts/setup_ollama.sh
./scripts/setup_ollama.sh
```

Check that models are there:

```powershell
ollama list
```

You should see `nomic-embed-text` and `llama3.2`.

---

## Step 3 — Turn them on in this project

Open `config.yaml` and set:

```yaml
embedding: "ollama"
embedding_model: "nomic-embed-text"

generator: "ollama"
ollama_model: "llama3.2"
ollama_base_url: "http://localhost:11434"
```

Then rebuild the index and chat:

```powershell
.\.venv\Scripts\python.exe skills/index_documents.py
.\.venv\Scripts\python.exe skills/start_chat.py
```

(Mac/Linux: use `python skills/...` after activating your venv.)

---

## Step 4 — Stay on the light path (no Ollama)

In `config.yaml`:

```yaml
embedding: "tfidf"
generator: "stub"
```

Then re-index. This is the safest default for the shared workshop.

---

## If something goes wrong

| Problem | Try this |
|---------|----------|
| `ollama` not found | Reopen the terminal after install, or use the full path / setup script |
| Pull is slow | That’s normal — models are large; leave it running |
| “Ollama not reachable” | Open the Ollama app, wait a few seconds, try again |
| Embedding errors | Run `ollama pull nomic-embed-text` again, then re-index |
| Computer feels slow | Use the light path (`tfidf` + `stub`) instead |

---

## What each model does in this project

1. Your docs are chunked  
2. **`nomic-embed-text`** makes fingerprints for search  
3. Best chunks are found  
4. **`llama3.2`** writes the answer from those chunks
