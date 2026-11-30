# How to make your own AI assistant (simple guide)

This folder is a starter AI assistant.  
You put **your documents** in, then you can **ask questions** about them in a chat.

For this workshop, fun sample texts work great — a made-up café menu, a club FAQ, hobby notes, or anything you’re happy to share with the group.

---

## What you will do (big picture)

1. Put your text files in a folder called `knowledge`
2. Tell the computer to **read and index** those files
3. **Chat** and ask questions about them

---

## Step 1 — Open this project

1. Open **Cursor**
2. Click **File → Open Folder**
3. Choose the folder named `my-ai-assistant`
4. Open a terminal: **Terminal → New Terminal**

A terminal is the box at the bottom where you type commands.  
Copy the commands from this guide and press **Enter**.

---

## Step 2 — Install the small tools (once)

In the terminal, copy and paste these **two** lines, one at a time:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

Wait until it finishes. You only do this the first time.

If something says “python not found”, ask a facilitator for help installing Python.

---

## Step 3 — Add your information

1. In the left file list, open the folder called **`knowledge`**
2. Put your `.txt` files there (examples: `hours.txt`, `prices.txt`, `faq.txt`)
3. Optional starter samples: copy from `examples/northwind/` into `knowledge/`
4. Open a file and type (or paste) the information you want the assistant to know
5. Save the file (**Ctrl+S**)

Tip: write clear short paragraphs. The assistant can only answer from what you put here.  
Your `knowledge/*.txt` files stay on your laptop (they are not uploaded to Git).

---

## Step 4 — Give your assistant a name (optional)

1. Open the file **`config.yaml`**
2. Change:
   - `assistant_name` → your assistant’s name  
   - `audience` → who will use it  
3. Save the file

You can also open **`prompts/system.md`** and change the tone (friendly, short answers, etc.).

---

## Step 5 — Index your documents

This step means: “read my files and make them searchable.”

In the terminal, paste:

```powershell
.\.venv\Scripts\python.exe skills/index_documents.py
```

When it works, you should see:

- a list of your document names  
- how many “chunks” (pieces) were made  
- a message that it was saved  

**Important:** every time you change files in `knowledge`, run this command again.

---

## Step 6 — Start chatting

In the terminal, paste:

```powershell
.\.venv\Scripts\python.exe skills/start_chat.py
```

Then:

1. Type your question next to `You:`
2. Press **Enter**
3. Read the answer
4. Ask more questions
5. When finished, type `quit` and press **Enter**

### Quick test ideas

- Ask something that **is** in your documents  
- Ask something that is **not** in your documents  
  (a good assistant should say it cannot find that)

### One question without opening full chat

```powershell
.\.venv\Scripts\python.exe skills/ask_once.py "What are the opening hours?"
```

(Change the question inside the quotes.)

---

## If something goes wrong

| What you see | What to try |
|--------------|-------------|
| `python` not found | Ask a facilitator to install Python |
| No module / package error | Run Step 2 again |
| “No index” / FileNotFound | Run Step 5 (index) first |
| Chat answers about the old shop | You still have old sample files, or you forgot to re-index after changing `knowledge` |
| Script / permission errors on Windows | Use the long `.\.venv\Scripts\python.exe …` commands from this guide (do not look for other activate scripts) |

---

## You’re done when

- [ ] Your own `.txt` files are in `knowledge`
- [ ] Index command finished successfully
- [ ] Chat answers a question using your documents
- [ ] Chat does **not** invent facts for a missing topic

---

## Optional — Ollama (real answers + neural embeddings)

Only if facilitators ask, or you want the stretch path:

1. Read **`OLLAMA_SETUP.md`**
2. Or run **`scripts/setup_ollama.ps1`** (Windows) / **`scripts/setup_ollama.sh`** (Mac/Linux)
3. Turn on `embedding: ollama` and `generator: ollama` in `config.yaml`
4. Re-index, then chat

The basic workshop works without Ollama (`tfidf` + `stub`).

---

## Need help from Cursor?

Paste this into the Cursor chat:

> Keep the Python skills in `skills/`. Help me put my documents in `knowledge/`, update `config.yaml` if needed, re-index, and test one question that is in my docs and one that is not. Keep the stub generator unless Ollama is already set up.
