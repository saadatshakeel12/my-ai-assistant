"""Python helper skills for the workshop RAG assistant.

These are normal Python modules participants (and Cursor) call:
  - indexing: load docs, chunk, build searchable index
  - retrieve: find top passages for a question
  - generate: stub or local Ollama answer
  - chat: interactive Q&A loop
"""

from .indexing import build_index, load_index, save_index
from .retrieve import retrieve
from .generate import generate_answer
from .chat import start_chat

__all__ = [
    "build_index",
    "load_index",
    "save_index",
    "retrieve",
    "generate_answer",
    "start_chat",
]
