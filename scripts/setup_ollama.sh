#!/usr/bin/env bash
# Optional helper: download Ollama models used by this project.
# Run from the project folder:
#   chmod +x scripts/setup_ollama.sh
#   ./scripts/setup_ollama.sh

set -euo pipefail

if ! command -v ollama >/dev/null 2>&1; then
  echo ""
  echo "Ollama is not installed (or not on PATH)."
  echo "1) Download and install from: https://ollama.com/download"
  echo "2) Make sure the Ollama app/service is running"
  echo "3) Run this script again"
  echo ""
  exit 1
fi

echo "Downloading embedding model: nomic-embed-text ..."
ollama pull nomic-embed-text
echo ""
echo "Downloading chat model: llama3.2 ..."
ollama pull llama3.2
echo ""
echo "Installed models:"
ollama list
echo ""
echo "Next:"
echo "  1) In config.yaml set embedding: ollama and generator: ollama"
echo "  2) Re-index: python skills/index_documents.py"
echo "  3) Chat:     python skills/start_chat.py"
