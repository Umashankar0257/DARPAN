"""
ingest/ingest_documents.py
One-time script to ingest HR policy documents into ChromaDB vector store.
Run this ONCE before starting the app:  python ingest/ingest_documents.py
"""
import os
import sys
import io

# Fix encoding on Windows
if sys.stdout.encoding != 'utf-8':
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

# Allow imports from project root
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import Chroma
from langchain_community.document_loaders import PyPDFLoader, TextLoader
from langchain_core.documents import Document

from models.ollama_config import get_embeddings

# Where to persist the vector store
CHROMA_PERSIST_DIR = os.path.join(os.path.dirname(__file__), "..", "embeddings", "chroma_store")
COLLECTION_NAME = "hr_policies"


def load_text_documents() -> list[Document]:
    """Load HR policy text from our Python data files (fallback if no PDFs)."""
    from data.leave_policy import get_leave_policy_text
    from data.service_rules import get_service_rules_text

    documents = []
    sources = {
        "leave_policy.txt": get_leave_policy_text(),
        "service_rules.txt": get_service_rules_text(),
    }
    for source_name, text in sources.items():
        # Each section separated by === becomes its own document for better retrieval
        sections = [s.strip() for s in text.split("=" * 40) if s.strip()]
        for i, section in enumerate(sections):
            if len(section) > 100:  # Skip very short sections
                documents.append(Document(
                    page_content=section,
                    metadata={"source": source_name, "section": i}
                ))
    return documents


def load_pdf_documents(pdf_dir: str) -> list[Document]:
    """Load PDF documents from a directory if they exist."""
    documents = []
    if not os.path.exists(pdf_dir):
        return documents

    for filename in os.listdir(pdf_dir):
        if filename.endswith(".pdf"):
            pdf_path = os.path.join(pdf_dir, filename)
            try:
                loader = PyPDFLoader(pdf_path)
                docs = loader.load()
                for doc in docs:
                    doc.metadata["source"] = filename
                documents.extend(docs)
                print(f"  ✅ Loaded PDF: {filename} ({len(docs)} pages)")
            except Exception as e:
                print(f"  ⚠️  Failed to load {filename}: {e}")
    return documents


def create_vector_store() -> Chroma:
    """
    Build the ChromaDB vector store from HR policy documents.
    Chunks text and creates embeddings using local Ollama.
    """
    print("=" * 60)
    print("HR POLICY DOCUMENT INGESTION")
    print("=" * 60)

    # 1. Load documents
    print("\n📄 Loading HR policy documents...")
    documents = load_text_documents()

    # Also load any PDFs from data/ directory
    data_dir = os.path.join(os.path.dirname(__file__), "..", "data")
    pdf_docs = load_pdf_documents(data_dir)
    documents.extend(pdf_docs)

    print(f"   Loaded {len(documents)} document sections total.")

    if not documents:
        print("❌ No documents found! Check data/ directory.")
        return None

    # 2. Split into chunks
    print("\n✂️  Splitting into chunks...")
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=600,
        chunk_overlap=80,
        separators=["\n\n", "\n", ".", "!", "?", ",", " "],
    )
    chunks = splitter.split_documents(documents)
    print(f"   Created {len(chunks)} chunks.")

    # 3. Create embeddings and store in ChromaDB
    print("\n🔢 Creating embeddings with Ollama (nomic-embed-text)...")
    print("   (This may take a few minutes on first run...)")

    embeddings = get_embeddings()

    # Remove old store if exists
    import shutil
    if os.path.exists(CHROMA_PERSIST_DIR):
        shutil.rmtree(CHROMA_PERSIST_DIR)
        print(f"   Old vector store cleared.")

    os.makedirs(CHROMA_PERSIST_DIR, exist_ok=True)

    vector_store = Chroma.from_documents(
        documents=chunks,
        embedding=embeddings,
        collection_name=COLLECTION_NAME,
        persist_directory=CHROMA_PERSIST_DIR,
    )

    print(f"\n✅ Vector store created successfully!")
    print(f"   Location: {CHROMA_PERSIST_DIR}")
    print(f"   Total chunks indexed: {len(chunks)}")
    print("=" * 60)

    return vector_store


def get_vector_store() -> Chroma:
    """Load the existing vector store (for use by the RAG agent)."""
    embeddings = get_embeddings()
    return Chroma(
        collection_name=COLLECTION_NAME,
        embedding_function=embeddings,
        persist_directory=CHROMA_PERSIST_DIR,
    )


def vector_store_exists() -> bool:
    """Check if the vector store has already been created."""
    return (
        os.path.exists(CHROMA_PERSIST_DIR) and
        len(os.listdir(CHROMA_PERSIST_DIR)) > 0
    )


if __name__ == "__main__":
    create_vector_store()
