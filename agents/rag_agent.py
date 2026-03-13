"""
agents/rag_agent.py - SIMPLIFIED VERSION
RAG (Retrieval-Augmented Generation) for HR policy questions.
Uses modern LangChain API without deprecated RetrievalQA.
"""
import os
from models.ollama_config import get_chat_llm
from utils.prompts import RAG_SYSTEM_PROMPT
from utils.guardrails import fallback_response

_vector_store = None


def get_vector_store():
    """Get or load the ChromaDB vector store."""
    global _vector_store
    if _vector_store is None:
        from ingest.ingest_documents import get_vector_store as load_vs, vector_store_exists
        if not vector_store_exists():
            raise RuntimeError(
                "Vector store not found! Please run:\n"
                "  python ingest/ingest_documents.py"
            )
        _vector_store = load_vs()
    return _vector_store


def query_hr_policies(question: str) -> str:
    """
    Answer a policy question using RAG over HR documents.

    Args:
        question: Natural language HR policy question

    Returns:
        A policy answer grounded in retrieved HR documents.
    """
    try:
        # Retrieve relevant documents
        vector_store = get_vector_store()
        retrieved_docs = vector_store.similarity_search(question, k=3)

        if not retrieved_docs:
            return fallback_response("policy")

        # Format context from retrieved documents
        context = "\n\n---\n\n".join([
            f"**{doc.metadata.get('source', 'HR Policy')}**\n{doc.page_content}"
            for doc in retrieved_docs
        ])

        # Create prompt with context
        prompt = RAG_SYSTEM_PROMPT.format(
            context=context,
            question=question
        )

        # Get LLM response
        llm = get_chat_llm(temperature=0.0)
        response = llm.invoke(prompt)
        answer = response.content.strip()

        if not answer or len(answer) < 10:
            return fallback_response("policy")

        # Add source attribution
        sources = set(doc.metadata.get("source", "HR Policy") for doc in retrieved_docs)
        source_str = ", ".join(sources)
        answer += f"\n\n📄 *Source: {source_str}*"

        return answer

    except RuntimeError as e:
        return str(e)
    except Exception as e:
        print(f"[RAG Agent Error] {e}")
        return fallback_response("policy")


def get_relevant_chunks(question: str, k: int = 3) -> list[dict]:
    """
    Return raw retrieved chunks for a question (debugging).
    """
    try:
        vs = get_vector_store()
        docs = vs.similarity_search(question, k=k)
        return [
            {"content": d.page_content, "source": d.metadata.get("source", "unknown")}
            for d in docs
        ]
    except Exception as e:
        return [{"content": f"Error: {e}", "source": "error"}]
