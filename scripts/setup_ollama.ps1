# Optional helper: download Ollama models used by this project.
# Run from the project folder:
#   .\scripts\setup_ollama.ps1

$ErrorActionPreference = "Stop"

function Find-Ollama {
    $cmd = Get-Command ollama -ErrorAction SilentlyContinue
    if ($cmd) { return $cmd.Source }
    $candidate = Join-Path $env:LOCALAPPDATA "Programs\Ollama\ollama.exe"
    if (Test-Path $candidate) { return $candidate }
    return $null
}

$ollama = Find-Ollama
if (-not $ollama) {
    Write-Host ""
    Write-Host "Ollama is not installed (or not on PATH)."
    Write-Host "1) Download and install from: https://ollama.com/download"
    Write-Host "2) Open the Ollama app"
    Write-Host "3) Run this script again"
    Write-Host ""
    exit 1
}

Write-Host "Using: $ollama"
Write-Host ""
Write-Host "Downloading embedding model: nomic-embed-text ..."
& $ollama pull nomic-embed-text
Write-Host ""
Write-Host "Downloading chat model: llama3.2 ..."
& $ollama pull llama3.2
Write-Host ""
Write-Host "Installed models:"
& $ollama list
Write-Host ""
Write-Host "Next:"
Write-Host "  1) In config.yaml set embedding: ollama and generator: ollama"
Write-Host "  2) Re-index: .\.venv\Scripts\python.exe skills/index_documents.py"
Write-Host "  3) Chat:     .\.venv\Scripts\python.exe skills/start_chat.py"
