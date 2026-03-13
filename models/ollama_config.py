"""
models/ollama_config.py
Centralised Ollama model configuration for the HR AI Assistant.
"""
from langchain_ollama import ChatOllama, OllamaEmbeddings

# ─── Model names (change here to switch models) ───────────────────────────────
CHAT_MODEL      = "tinyllama"  # Lightweight model for resource-constrained environments
EMBEDDING_MODEL  = "nomic-embed-text"  # or "mxbai-embed-large"
TEMPERATURE      = 0.0               # 0 = deterministic, good for SQL + facts

# ─── Ollama base URL ──────────────────────────────────────────────────────────
OLLAMA_BASE_URL  = "http://localhost:11434"


def get_chat_llm(temperature: float = TEMPERATURE) -> ChatOllama:
    """Return a ChatOllama instance (for SQL agent, RAG, router)."""
    return ChatOllama(
        model=CHAT_MODEL,
        base_url=OLLAMA_BASE_URL,
        temperature=temperature,
    )


def get_embeddings() -> OllamaEmbeddings:
    """Return Ollama embeddings (for ChromaDB RAG)."""
    return OllamaEmbeddings(
        model=EMBEDDING_MODEL,
        base_url=OLLAMA_BASE_URL,
    )
