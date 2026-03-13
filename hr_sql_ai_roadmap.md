# 🏛️ HR SQL AI Assistant — Complete Architecture Roadmap

> **Stack:** Ollama (local LLM) · Streamlit · LangGraph · LangChain · ChromaDB · SQLite · Python

---

## 🗺️ Phase Overview

```mermaid
flowchart LR
    P1["🔧 Phase 1\nFoundation\n(SQLite + Streamlit)"]
    P2["🤖 Phase 2\nSQL Agent\n(LangChain)"]
    P3["📚 Phase 3\nRAG Pipeline\n(ChromaDB)"]
    P4["🧠 Phase 4\nLangGraph Router"]
    P5["🛡️ Phase 5\nGuardrails + Memory"]
    P6["📊 Phase 6\nEval + Fine-Tune"]

    P1 --> P2 --> P3 --> P4 --> P5 --> P6
```

---

## 🏗️ 1. Full Production Architecture

```mermaid
flowchart TD
    USER["👤 HR Employee\n'How many leaves do I have?'"]
    UI["🖥️ STREAMLIT UI\nChat Interface"]
    ROUTER["🧠 LANGGRAPH ORCHESTRATOR\nIntent Detection + Routing"]
    MEMORY["💬 CHAT MEMORY\nConversationBufferMemory"]

    SQL_AGENT["🔍 SQL AGENT\nLangChain SQLAgent"]
    RAG_AGENT["📖 RAG RETRIEVER\nChromaDB Vector Search"]
    GEN_LLM["🗣️ GENERAL LLM\nOllama Fallback"]

    HR_DB["🗃️ HR SQLite DATABASE\nemployees · leave · payroll · attendance"]
    VECTOR_DB["📦 VECTOR DATABASE\nChromaDB / FAISS"]
    POLICY_DOCS["📄 POLICY DOCUMENTS\nleave_rules.pdf\nhr_manual.pdf\nsalary_policy.pdf"]

    LLM_ENGINE["🦙 OLLAMA LLM ENGINE\nLlama3 / Mistral / Phi-3"]
    GUARDRAILS["🛡️ GUARDRAILS\nHallucination Control"]
    RESPONSE["✅ USER-FRIENDLY ANSWER"]

    USER --> UI --> ROUTER
    ROUTER --> MEMORY
    ROUTER --> SQL_AGENT
    ROUTER --> RAG_AGENT
    ROUTER --> GEN_LLM

    SQL_AGENT --> HR_DB
    RAG_AGENT --> VECTOR_DB
    POLICY_DOCS --> VECTOR_DB

    HR_DB --> LLM_ENGINE
    VECTOR_DB --> LLM_ENGINE
    GEN_LLM --> LLM_ENGINE

    LLM_ENGINE --> GUARDRAILS --> RESPONSE
```

---

## 🎯 2. Intent Router — Question Classification

```mermaid
flowchart TD
    Q["User Question"]
    ROUTER["🧠 LangGraph Intent Router"]

    SQL["📊 SQL PATH\n• Leave balance\n• Salary details\n• Retirement date\n• Attendance records"]
    RAG["📖 RAG PATH\n• Maternity leave rules\n• Promotion policy\n• Probation period\n• Leave encashment rules"]
    HYBRID["🔀 HYBRID PATH\n• Can I encash leave?\n• Will I get pension?\n• What benefits at retirement?"]
    GEN["💬 GENERAL PATH\n• Greetings\n• How to use this bot\n• General HR queries"]

    Q --> ROUTER
    ROUTER --> SQL
    ROUTER --> RAG
    ROUTER --> HYBRID
    ROUTER --> GEN
```

> **Key insight:** The router reads intent, then delegates — the LLM never touches the full database.

---

## 🗃️ 3. SQLite Database Schema Design

```mermaid
erDiagram
    EMPLOYEES {
        int employee_id PK
        string name
        string designation
        string grade
        string department
        string division
        string section
        string reporting_officer
        date date_of_joining
        date retirement_date
        string service_status
        string category
    }

    LEAVE_BALANCE {
        int id PK
        int employee_id FK
        int casual_leave
        int earned_leave
        int half_pay_leave
        int medical_leave
        int maternity_leave
        int year
    }

    PAYROLL {
        int id PK
        int employee_id FK
        float basic_salary
        float da
        float hra
        float ta
        float gross_salary
        float net_salary
        float pf_deduction
        date pay_month
    }

    ATTENDANCE {
        int id PK
        int employee_id FK
        date attendance_date
        string status
        time check_in
        time check_out
    }

    EMPLOYEES ||--o{ LEAVE_BALANCE : "has"
    EMPLOYEES ||--o{ PAYROLL : "receives"
    EMPLOYEES ||--o{ ATTENDANCE : "logs"
```

---

## 🔍 4. SQL Agent Flow (How It Works Safely)

```mermaid
sequenceDiagram
    participant U as 👤 User
    participant UI as 🖥️ Streamlit
    participant LG as 🧠 LangGraph
    participant SA as 🔍 SQL Agent
    participant LLM as 🦙 Ollama
    participant DB as 🗃️ SQLite

    U->>UI: "How many leaves do I have?"
    UI->>LG: Forward query
    LG->>SA: Route to SQL Agent
    SA->>LLM: "Given schema, generate SQL"
    LLM-->>SA: SELECT casual_leave, earned_leave FROM leave_balance WHERE employee_id=?
    SA->>DB: Execute SQL (read-only)
    DB-->>SA: {casual_leave: 4, earned_leave: 12}
    SA->>LLM: Format result as friendly answer
    LLM-->>UI: "You have 4 Casual Leaves & 12 Earned Leaves"
    UI-->>U: ✅ Friendly response
```

> [!IMPORTANT]
> Only the **schema** is given to the LLM upfront — never the full table data. Only the query result rows are returned to the LLM for formatting.

---

## 📚 5. RAG Pipeline (HR Policy Documents)

```mermaid
flowchart LR
    subgraph INGESTION ["📥 One-Time Ingestion"]
        PDF["📄 HR Policy PDFs\nleave_rules.pdf\nhr_manual.pdf"] --> LOAD["Document Loader\nPyPDF / Docx2txt"]
        LOAD --> CHUNK["Text Chunker\n~500 tokens / chunk\n50 token overlap"]
        CHUNK --> EMBED["Embeddings\nOllama nomic-embed-text\nor BGE-small"]
        EMBED --> VECDB["📦 ChromaDB\nVector Store"]
    end

    subgraph RETRIEVAL ["🔍 Real-Time Retrieval"]
        Q["User Policy Question"] --> QEMBED["Query Embedding"]
        QEMBED --> SEARCH["Similarity Search\nTop-3 chunks"]
        SEARCH --> VECDB
        VECDB --> CONTEXT["Relevant Context\n(small paragraphs only)"]
        CONTEXT --> LLM["🦙 Ollama LLM"]
        LLM --> ANS["✅ Policy Answer"]
    end
```

---

## 🧠 6. LangGraph Orchestrator — State Machine

```mermaid
stateDiagram-v2
    [*] --> ReceiveQuery
    ReceiveQuery --> ClassifyIntent

    ClassifyIntent --> SQLPath : employee data query
    ClassifyIntent --> RAGPath : policy/rules query
    ClassifyIntent --> HybridPath : both needed
    ClassifyIntent --> GeneralPath : small talk / unknown

    SQLPath --> GenerateSQL
    GenerateSQL --> ValidateSQL
    ValidateSQL --> ExecuteQuery
    ExecuteQuery --> FormatResponse

    RAGPath --> EmbedQuery
    EmbedQuery --> RetrieveChunks
    RetrieveChunks --> FormatResponse

    HybridPath --> SQLPath
    HybridPath --> RAGPath

    GeneralPath --> FormatResponse
    FormatResponse --> GuardrailCheck

    GuardrailCheck --> FinalAnswer : passed
    GuardrailCheck --> FallbackAnswer : hallucination detected

    FinalAnswer --> [*]
    FallbackAnswer --> [*]
```

---

## 🛡️ 7. Guardrails — Hallucination Control

```mermaid
flowchart TD
    RAW["Raw LLM Output"]
    G1{"Is answer\ngrounded in\nSQL result or\nRAG context?"}
    G2{"Does answer\ncontain dangerous\nSQL operations?"}
    G3{"Confidence\nscore > 0.7?"}

    PASS["✅ Send to User"]
    FALLBACK["⚠️ 'I couldn't find that\ninformation in HR records.\nPlease contact HR department.'"]

    RAW --> G1
    G1 -->|Yes| G2
    G1 -->|No| FALLBACK
    G2 -->|Safe| G3
    G2 -->|Unsafe| FALLBACK
    G3 -->|Yes| PASS
    G3 -->|No| FALLBACK
```

> [!WARNING]
> Always block `DELETE`, `UPDATE`, `DROP`, `INSERT` SQL generation. Use `SQLDatabaseToolkit` with `read_only=True`.

---

## 💬 8. Chat Memory Architecture

```mermaid
flowchart LR
    T1["Turn 1\nUser: How many leaves do I have?\nAI: 8 Earned, 4 Casual"]
    T2["Turn 2\nUser: Can I encash them?\n(AI must know 'them' = earned leaves)"]
    T3["Turn 3\nUser: What is the max limit?\n(AI must know context = encashment)"]

    MEM["ConversationBufferMemory\n(last 5 turns)"]

    T1 --> MEM --> T2
    T2 --> MEM --> T3

    MEM --> LLM["🦙 Ollama\n(gets full context window)"]
```

---

## 📊 9. Evaluation Framework

| Category | Sample Question | Expected Answer | Metric |
|---|---|---|---|
| Leave SQL | How many CL do I have? | 4 | SQL Accuracy |
| Policy RAG | Maternity leave duration? | 180 days | Retrieval F1 |
| Hybrid | Can I encash earned leave? | Yes, up to 300 days | Answer Correctness |
| Hallucination | Who is the CEO of HR? | "Not in HR records" | Hallucination Rate |
| Memory | (Follow-up) Can I encash them? | Refers to prior leaves | Context Recall |

```mermaid
flowchart LR
    DS["📋 100-Question\nEval Dataset"] --> RUN["Run AI Assistant"]
    RUN --> METRICS["Compute Metrics\n• Answer Correctness\n• SQL Accuracy\n• Hallucination Rate\n• Latency (ms)"]
    METRICS --> REPORT["📊 Evaluation Report\n(LangSmith / RAGAS)"]
```

---

## 🔧 10. Fine-Tuning Decision Tree

```mermaid
flowchart TD
    START["Does RAG + SQL give\ncorrect answers?"]
    START -->|Yes ✅| DONE["You DON'T need fine-tuning.\nRAG + SQL is enough."]
    START -->|No ❌| CHECK["Are errors due to:\nwrong SQL generation?"]
    CHECK -->|Yes| FT_SQL["Fine-tune for\nSQL generation\n(Text-to-SQL dataset)"]
    CHECK -->|No| CHECK2["Are errors due to:\nHR terminology misunderstanding?"]
    CHECK2 -->|Yes| FT_HR["Fine-tune on\nHR Q&A pairs\n(QLoRA, 500+ examples)"]
    CHECK2 -->|No| PROMPT["Improve system\nprompt engineering first"]
```

> [!NOTE]
> **Recommended order:** RAG → SQL Agent → Prompt Engineering → Fine-tuning (last resort). Fine-tuning is needed only if the model consistently misunderstands HR abbreviations (EL, CL, HPL, DA, HRA etc.).

---

## 📁 11. Project Folder Structure

```
hr-ai-assistant/
│
├── app.py                        # Streamlit main UI
│
├── agents/
│   ├── sql_agent.py              # LangChain SQL Agent
│   ├── rag_agent.py              # ChromaDB RAG retriever
│   ├── router.py                 # LangGraph intent router
│   └── tools.py                  # Tool definitions (get_leave_balance etc.)
│
├── database/
│   ├── hr.db                     # SQLite HR database
│   └── schema.sql                # DB schema definition
│
├── data/
│   ├── leave_rules.pdf           # HR policy documents
│   ├── hr_manual.pdf
│   └── salary_policy.pdf
│
├── embeddings/
│   └── chroma_store/             # ChromaDB persisted vector store
│
├── utils/
│   ├── prompts.py                # System prompts
│   ├── guardrails.py             # Hallucination checks
│   ├── memory.py                 # Chat history management
│   └── evaluator.py              # RAGAS evaluation scripts
│
├── ingest/
│   └── ingest_documents.py       # One-time PDF → ChromaDB pipeline
│
├── models/
│   └── ollama_config.py          # Ollama model configuration
│
├── eval/
│   └── test_questions.json       # 100-question evaluation dataset
│
└── requirements.txt
```

---

## 🛠️ 12. Tech Stack Summary

| Layer | Technology | Why |
|---|---|---|
| **UI** | Streamlit | Fast HR chat interface |
| **Orchestration** | LangGraph | State machine routing (SQL/RAG/General) |
| **SQL Agent** | LangChain SQLAgent | Text-to-SQL with SQLite |
| **RAG** | ChromaDB + LangChain | Policy document retrieval |
| **Embeddings** | `nomic-embed-text` (Ollama) | 100% local, no API cost |
| **LLM** | Ollama (Llama3 / Mistral) | Local, private HR data stays local |
| **Database** | SQLite (SQLite Workbench) | Your existing HR DB |
| **Memory** | LangChain ConversationBufferMemory | Multi-turn chat context |
| **Guardrails** | Custom prompt + output validator | Prevent hallucinations |
| **Evaluation** | RAGAS / LangSmith | Measure correctness + hallucination |
| **Fine-tuning** | QLoRA via HuggingFace PEFT | Optional, only if needed |

---

## 🚀 13. Build Phases — Step-by-Step

```mermaid
gantt
    title HR AI Assistant Build Roadmap
    dateFormat  YYYY-MM-DD
    section Phase 1 - Foundation
    Setup SQLite DB + Schema           :p1a, 2026-03-13, 2d
    Build Streamlit Chat UI            :p1b, after p1a, 2d
    Connect Ollama (llama3)            :p1c, after p1b, 1d

    section Phase 2 - SQL Agent
    LangChain SQL Agent setup          :p2a, after p1c, 2d
    Test 20 SQL questions              :p2b, after p2a, 1d

    section Phase 3 - RAG Pipeline
    Ingest HR policy PDFs              :p3a, after p2b, 2d
    ChromaDB vector store              :p3b, after p3a, 1d
    Test 20 policy questions           :p3c, after p3b, 1d

    section Phase 4 - LangGraph Router
    Build intent classifier            :p4a, after p3c, 2d
    Connect SQL + RAG + General paths  :p4b, after p4a, 2d

    section Phase 5 - Polish
    Add chat memory                    :p5a, after p4b, 1d
    Add guardrails                     :p5b, after p5a, 1d
    UI polish + response formatting    :p5c, after p5b, 1d

    section Phase 6 - Evaluate
    Run 100-question eval              :p6a, after p5c, 2d
    Fine-tune if needed                :p6b, after p6a, 3d
```

---

## 💡 14. Example End-to-End Conversations

### Example A — SQL Query
```
Employee: How many leaves do I have left?

[Router → SQL Agent]
SQL: SELECT casual_leave, earned_leave, half_pay_leave
     FROM leave_balance WHERE employee_id = 'EMP042'

AI: Here is your current leave balance:
    • Casual Leave (CL)    : 4 days
    • Earned Leave (EL)    : 12 days
    • Half Pay Leave (HPL) : 6 days
```

### Example B — Policy RAG
```
Employee: What is the maternity leave rule?

[Router → RAG Agent → Retrieved from hr_manual.pdf]

AI: As per HR Policy (Section 4.2):
    Female employees are entitled to 180 days of paid
    maternity leave. This can be availed before and after
    delivery. A medical certificate must be submitted.
```

### Example C — Hybrid (SQL + RAG)
```
Employee: Can I encash my earned leaves at retirement?

[Router → Hybrid → RAG + SQL]

RAG: Policy allows encashment of up to 300 days of EL.
SQL: Your EL balance = 245 days.

AI: Yes! According to HR policy, you can encash up to
    300 days of Earned Leave at retirement.
    Your current balance is 245 EL days, all of which
    are eligible for encashment.
```

### Example D — Memory Context
```
Employee: How many CL do I have?
AI: You have 4 Casual Leaves remaining.

Employee: Can I carry them forward?    ← AI remembers "them" = CL
AI: Casual Leaves cannot be carried forward to the next
    year as per HR policy. Unused CL lapses on Dec 31.
```

---

> [!TIP]
> **Start here:** Build Phase 1 (SQLite + Streamlit + Ollama connection) first. Get a "Hello from LLM" reply working before adding SQL Agent or RAG. This validates your local Ollama setup is working correctly.
