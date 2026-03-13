# HR SQL AI Assistant

## 🚀 Quick Start (3 Steps)

### Step 1 — Setup Ollama (Local LLM)
```bash
# Download Ollama from https://ollama.ai
# After installation, start it in a terminal:
ollama serve

# In a new terminal, pull the required models:
ollama pull tinyllama          # Lightweight chat model
ollama pull nomic-embed-text   # Embeddings for RAG
```

### Step 2 — Setup Database & Vector Store
```bash
# Database already created with sample data!
# Vector store already ingested!
# Both are ready to use at: database/hr.db and embeddings/chroma_store/
```

### Step 3 — Launch the App
```bash
streamlit run app.py
```

Open your browser at: **http://localhost:8501**

---

## 📖 Complete Setup Guide

See **SETUP.md** for detailed installation, troubleshooting, and architecture overview.

---

## 📁 Project Structure

```
hr-ai-assistant/
├── app.py                        ← Streamlit UI (run this)
├── requirements.txt
│
├── agents/
│   ├── sql_agent.py              ← LangChain SQL Agent
│   ├── rag_agent.py              ← ChromaDB RAG Agent
│   └── router.py                 ← LangGraph Intent Router
│
├── database/
│   ├── hr.db                     ← SQLite HR Database (auto-created)
│   ├── schema.sql                ← Table definitions
│   └── seed_data.py              ← Sample HR data (10 employees)
│
├── data/
│   ├── leave_policy.py           ← HR Leave Policy document
│   └── service_rules.py          ← Salary & Service rules
│
├── embeddings/
│   └── chroma_store/             ← ChromaDB vector store (auto-created)
│
├── ingest/
│   └── ingest_documents.py       ← PDF/text → ChromaDB pipeline
│
├── models/
│   └── ollama_config.py          ← Change LLM model here
│
└── utils/
    ├── prompts.py                ← All system prompts
    ├── guardrails.py             ← SQL safety + hallucination control
    └── memory.py                 ← Chat history management
```

---

## 🦙 Ollama Setup

Make sure Ollama is running with the required models:

```bash
# Start Ollama (if not running)
ollama serve

# Pull required models
ollama pull llama3
ollama pull nomic-embed-text
```

To switch to a different model, edit `models/ollama_config.py`:
```python
CHAT_MODEL = "mistral"   # or "phi3", "gemma2"
```

---

## 🤖 How It Works

| Question Type | Example | Route |
|---|---|---|
| 🔍 **SQL** | "How many leaves do I have?" | → LangChain SQLAgent → SQLite |
| 📖 **Policy** | "What is maternity leave rule?" | → ChromaDB RAG → Policy Docs |
| 🔀 **Hybrid** | "Can I encash my EL at retirement?" | → SQL + RAG merged |
| 💬 **General** | "Hello / How do I use this?" | → Direct Ollama LLM |

---

## 📊 Sample HR Database

10 fictional employees with:
- ✅ Leave balances (CL, EL, HPL, Medical, Maternity)
- ✅ Payroll records (Basic, DA, HRA, TA, Net Salary)  
- ✅ Attendance logs (March 2026)
- ✅ Employee profiles (designation, department, retirement date)

---

## ➕ Adding Your Own HR Policy PDFs

Place your PDF files in the `data/` folder, then re-run:
```bash
python ingest/ingest_documents.py
```

Supported formats: `.pdf`, `.docx`, `.txt`
