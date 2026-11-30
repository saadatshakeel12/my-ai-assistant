# Example documents

Safe starter `.txt` files for the workshop (fictional Northwind shop).

Copy them into `knowledge/` before indexing:

```powershell
Copy-Item examples\northwind\*.txt knowledge\
```

Then run:

```powershell
.\.venv\Scripts\python.exe skills/index_documents.py
```
