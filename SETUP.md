# 🚀 HR SQL AI Assistant - SETUP GUIDE

## Prerequisites
- Python 3.10+
- Ollama (for local LLM)
- Windows 10/11 or Mac or Linux

## Step-by-Step Setup

### 1. Install Dependencies ✅
Dependencies have been installed. View them with:
```bash
pip list | grep -E "langchain|chromadb|streamlit|ollama"
```

### 2. Setup Ollama (Local LLM) ⓘ
The assistant uses Ollama for local LLM inference (privacy-first approach).

**Installation:**
- Download from: https://ollama.ai
- After installation, start Ollama:
  ```bash
  ollama serve
  ```
  (Leave this terminal running)

**Pull Required Models:**
In a new terminal:
```bash
# Lightweight chat model (1.1B parameters, ~700MB)
ollama pull tinyllama

# Embedding model for RAG (44M parameters, ~25MB)
ollama pull nomic-embed-text
```

**To change models:** Edit `models/ollama_config.py`
```python
CHAT_MODEL = "llama2"  # or "mistral", "neural-chat", etc.
EMBEDDING_MODEL = "nomic-embed-text"  # or "mxbai-embed-large"
```

### 3. Database & Vector Store ✅
- ✅ Database created: `database/hr.db` (10 sample employees)
- ✅ Vector store created: `embeddings/chroma_store` (31 policy chunks)

To reset and re-seed:
```bash
rm database/hr.db
python database/seed_data.py
```

To re-ingest documents:
```bash
python ingest/ingest_documents.py
```

### 4. Launch the Application 🚀
```bash
streamlit run app.py
```

The app will open at: **http://localhost:8501**

---

## System Architecture

```
User Question
    ↓
🖥️  Streamlit UI (app.py)
    ↓
🧠 LangGraph Router (agents/router.py)
    ├─→ 📊 SQL Agent → SQLite Database (employees, leave, payroll, attendance)
    ├─→ 📖 RAG Agent → ChromaDB Vector Store (HR policy documents)
    ├─→ 🔀 Hybrid Agent → Both SQL + RAG
    └─→ 💬 General Agent → Direct LLM
    ↓
🦙 Ollama LLM (tinyllama or custom model)
    ↓
✅ Friendly Response → User
```

---

## Testing the System

Run the automated test suite:
```bash
python test_system.py
```

This verifies:
- ✓ Ollama LLM connection
- ✓ SQLite database
- ✓ ChromaDB vector store
- ✓ SQL agent
- ✓ RAG agent
- ✓ Intent router

---

## Example Questions to Try

### SQL Queries (Database)
- "How many leaves do I have?"
- "What is my current salary?"
- "When is my retirement date?"
- "Show my attendance for March"

### Policy Questions (RAG)
- "What is the maternity leave policy?"
- "Can I carry forward my casual leaves?"
- "What is the probation period?"
- "How many leaves are allowed per year?"

### Hybrid (Data + Policy)
- "Can I encash my earned leaves at retirement?"
- "Will I be eligible for promotion?"
- "How many EL days can I accumulate?"

### General Chat
- "Hello!"
- "How do I use this assistant?"
- "Help me with HR questions"

---

## Troubleshooting

### ❌ "Ollama connection refused"
- Make sure Ollama is running: `ollama serve`
- Check: http://localhost:11434/version

### ❌ "Model not found: tinyllama"
- Pull the model: `ollama pull tinyllama`
- Or switch to a different model in `models/ollama_config.py`

### ❌ "Vector store not found"
- Re-ingest documents: `python ingest/ingest_documents.py`

### ❌ Unicode/Encoding errors on Windows
- Already fixed! The scripts now handle UTF-8 encoding.

### ❌ "Low memory" errors
- Switch to a smaller model: `ollama pull mistral` or `ollama pull neural-chat`
- Or use a quantized version: `ollama pull llama2:7b-q2` (2-bit quantization)

---

## File Structure

```
hr-ai-assistant/
├── app.py                      ← Streamlit UI (run this)
├── test_system.py              ← Test all components
├── requirements.txt            ← Python dependencies (updated)
│
├── agents/
│   ├── sql_agent.py           ← LangChain SQL Agent
│   ├── rag_agent.py           ← ChromaDB RAG Retriever
│   └── router.py              ← LangGraph Intent Router
│
├── database/
│   ├── hr.db                  ← SQLite (auto-created)
│   ├── schema.sql             ← Table definitions
│   └── seed_data.py           ← Sample data (fixed encoding)
│
├── embeddings/
│   └── chroma_store/          ← ChromaDB vector store (auto-created)
│
├── ingest/
│   └── ingest_documents.py    ← Ingest HR policy docs (fixed encoding)
│
├── models/
│   └── ollama_config.py       ← Ollama config (updated to tinyllama)
│
├── utils/
│   ├── prompts.py             ← System prompts
│   ├── guardrails.py          ← SQL safety + hallucination checks
│   └── memory.py              ← Chat history management
│
├── data/
│   ├── leave_policy.py        ← Embedded HR leave policy
│   └── service_rules.py       ← Embedded salary & service rules
│
└── hr_sql_ai_roadmap.md       ← Architecture documentation
```

---

## What Was Completed ✅

1. ✅ **Python dependencies**: Installed all core packages
2. ✅ **Database setup**: Created SQLite with 10 employees, leave/payroll/attendance data
3. ✅ **ChromaDB indexing**: Ingested HR policy documents into vector store
4. ✅ **Ollama integration**: Configured for tinyllama (lightweight model)
5. ✅ **Encoding fixes**: Fixed Windows UTF-8 issues in seed_data.py and ingest_documents.py
6. ✅ **Model optimization**: Switched from `phi` to `tinyllama` for lower memory usage
7. ✅ **Requirements update**: Updated chromadb to v1.5.5+ (better Windows support)
8. ✅ **Test suite**: Created comprehensive test_system.py for verification

---

## Next Steps

1. **Start Ollama**: `ollama serve` (in one terminal)
2. **Pull model**: `ollama pull tinyllama` (if not already pulled)
3. **Start app**: `streamlit run app.py` (in another terminal)
4. **Test**: Open http://localhost:8501

---

## Support

For architecture details, see: `hr_sql_ai_roadmap.md`
For troubleshooting specific components, check individual module docstrings.

---

**Happy HR querying! 🎉**

