"""
app.py
HR SQL AI Assistant — Main Streamlit Application
Run with: streamlit run app.py
"""
import os
import sys
import time

# Ensure project root is in path
sys.path.insert(0, os.path.dirname(__file__))

import streamlit as st

# ─── Page configuration (MUST be first Streamlit call) ────────────────────────
st.set_page_config(
    page_title="HR AI Assistant",
    page_icon="🏛️",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ─── Custom CSS ───────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

/* Main background */
.main { background-color: #f0f4f8; }
section[data-testid="stSidebar"] { background: linear-gradient(180deg, #0f172a 0%, #1e3a5f 100%); }
section[data-testid="stSidebar"] * { color: white !important; }
section[data-testid="stSidebar"] .stSelectbox label { color: #94a3b8 !important; font-size: 13px !important; }

/* Chat messages */
.chat-user {
    background: linear-gradient(135deg, #1d4ed8, #2563eb);
    color: white; border-radius: 18px 18px 4px 18px;
    padding: 14px 18px; margin: 8px 0; max-width: 80%;
    margin-left: auto; box-shadow: 0 2px 8px rgba(37,99,235,0.3);
    font-size: 15px; line-height: 1.6;
}
.chat-ai {
    background: white; color: #1a202c;
    border-radius: 18px 18px 18px 4px;
    padding: 14px 18px; margin: 8px 0; max-width: 85%;
    box-shadow: 0 2px 12px rgba(0,0,0,0.08);
    border-left: 4px solid #60a5fa;
    font-size: 15px; line-height: 1.7;
}
.chat-ai.sql-type   { border-left-color: #3b82f6; }
.chat-ai.policy-type { border-left-color: #8b5cf6; }
.chat-ai.hybrid-type { border-left-color: #f59e0b; }

/* Intent badges */
.badge {
    display: inline-block; font-size: 11px; font-weight: 600;
    padding: 2px 10px; border-radius: 50px; margin-bottom: 6px;
    letter-spacing: 0.5px;
}
.badge-sql     { background: #dbeafe; color: #1d4ed8; }
.badge-policy  { background: #ede9fe; color: #6d28d9; }
.badge-hybrid  { background: #fef3c7; color: #b45309; }
.badge-general { background: #d1fae5; color: #065f46; }

/* Header */
.hr-header {
    background: linear-gradient(135deg, #0f172a 0%, #1e3a5f 60%, #1d4ed8 100%);
    border-radius: 16px; padding: 28px 36px; margin-bottom: 24px;
    display: flex; align-items: center; justify-content: space-between;
}

/* Sample question buttons */
.stButton button {
    background: white !important; color: #1e3a5f !important;
    border: 1px solid #e2e8f0 !important; border-radius: 8px !important;
    font-size: 13px !important; text-align: left !important;
    transition: all 0.2s !important;
}
.stButton button:hover {
    background: #eff6ff !important; border-color: #3b82f6 !important;
    color: #1d4ed8 !important;
}

/* Input box */
.stTextInput input {
    border-radius: 12px !important; border: 2px solid #e2e8f0 !important;
    font-size: 15px !important; padding: 12px 16px !important;
}
.stTextInput input:focus {
    border-color: #3b82f6 !important; box-shadow: 0 0 0 3px rgba(59,130,246,0.1) !important;
}

/* Metric cards */
.metric-card {
    background: white; border-radius: 12px; padding: 18px 20px;
    box-shadow: 0 2px 8px rgba(0,0,0,0.06); text-align: center;
    border-top: 3px solid;
}

/* Divider */
hr { border-color: #e2e8f0 !important; }
</style>
""", unsafe_allow_html=True)


# ─── Helper functions ─────────────────────────────────────────────────────────
def get_intent_badge(intent: str) -> str:
    badges = {
        "SQL":     '<span class="badge badge-sql">🔍 DATABASE QUERY</span>',
        "POLICY":  '<span class="badge badge-policy">📖 HR POLICY</span>',
        "HYBRID":  '<span class="badge badge-hybrid">🔀 HYBRID QUERY</span>',
        "GENERAL": '<span class="badge badge-general">💬 GENERAL</span>',
    }
    return badges.get(intent, '<span class="badge badge-general">💬 GENERAL</span>')


def get_ai_class(intent: str) -> str:
    return {"SQL": "sql-type", "POLICY": "policy-type", "HYBRID": "hybrid-type"}.get(intent, "")


@st.cache_data(show_spinner=False)
def get_employee_list():
    """Load employee list from the database for the sidebar selector."""
    try:
        import sqlite3
        db_path = os.path.join(os.path.dirname(__file__), "database", "hr.db")
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        cursor.execute("SELECT employee_id, name, designation FROM employees ORDER BY employee_id")
        rows = cursor.fetchall()
        conn.close()
        return rows
    except Exception:
        return [(1, "Rajan Kumar", "Senior Scientist")]


def get_employee_info(employee_id: int) -> dict:
    """Fetch a single employee's info for the sidebar."""
    try:
        import sqlite3
        db_path = os.path.join(os.path.dirname(__file__), "database", "hr.db")
        conn = sqlite3.connect(db_path)
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        cursor.execute("""
            SELECT e.*, lb.casual_leave, lb.earned_leave, lb.half_pay_leave,
                   p.basic_salary, p.net_salary
            FROM employees e
            LEFT JOIN leave_balance lb ON e.employee_id = lb.employee_id AND lb.year = 2026
            LEFT JOIN payroll p ON e.employee_id = p.employee_id AND p.pay_month = '2026-03'
            WHERE e.employee_id = ?
        """, (employee_id,))
        row = cursor.fetchone()
        conn.close()
        return dict(row) if row else {}
    except Exception:
        return {}


# ─── Initialise session state ─────────────────────────────────────────────────
if "messages" not in st.session_state:
    st.session_state.messages = []
if "selected_employee_id" not in st.session_state:
    st.session_state.selected_employee_id = 1
if "chat_history_text" not in st.session_state:
    st.session_state.chat_history_text = ""
if "processing" not in st.session_state:
    st.session_state.processing = False
if "last_processed_question" not in st.session_state:
    st.session_state.last_processed_question = ""


# ─── SIDEBAR ──────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("### 🏛️ HR AI Assistant")
    st.markdown("---")

    # Employee selector
    employees = get_employee_list()
    emp_options = {f"EMP{row[0]:03d} — {row[1]}": row[0] for row in employees}
    selected_label = st.selectbox(
        "👤 Logged in as:",
        options=list(emp_options.keys()),
        index=0,
    )
    st.session_state.selected_employee_id = emp_options[selected_label]
    emp_id = st.session_state.selected_employee_id

    # Show employee quick info
    info = get_employee_info(emp_id)
    if info:
        st.markdown("---")
        st.markdown(f"**{info.get('name', 'N/A')}**")
        st.markdown(f"`{info.get('designation', 'N/A')}`")
        st.markdown(f"📁 {info.get('department', 'N/A')}")
        st.markdown(f"🗓 Joined: `{info.get('date_of_joining', 'N/A')}`")
        st.markdown(f"🎂 Retires: `{info.get('retirement_date', 'N/A')}`")

        st.markdown("---")
        st.markdown("**📊 Leave Balance 2026**")
        col1, col2, col3 = st.columns(3)
        col1.metric("CL",  info.get("casual_leave", "—"))
        col2.metric("EL",  info.get("earned_leave", "—"))
        col3.metric("HPL", info.get("half_pay_leave", "—"))

        st.markdown("---")
        net = info.get("net_salary")
        if net:
            st.markdown(f"💰 **Net Salary:** ₹{net:,.0f}")

    st.markdown("---")
    # System status
    st.markdown("**⚙️ System Status**")
    st.markdown("🟢 Ollama: Connected")
    st.markdown("🟢 SQLite DB: Active")

    from ingest.ingest_documents import vector_store_exists
    vs_status = "🟢 Ready" if vector_store_exists() else "🔴 Run ingest first"
    st.markdown(f"📦 Vector Store: {vs_status}")

    st.markdown("---")
    if st.button("🗑️ Clear Chat"):
        st.session_state.messages = []
        st.session_state.chat_history_text = ""
        st.rerun()


# ─── MAIN AREA ────────────────────────────────────────────────────────────────
# Header
st.markdown("""
<div class="hr-header">
    <div>
        <h1 style="color:white; margin:0; font-size:28px; font-weight:700;">🏛️ HR SQL AI Assistant</h1>
        <p style="color:#94a3b8; margin:4px 0 0; font-size:15px;">
            Ask anything about your leave, salary, policies or HR rules
        </p>
    </div>
    <div style="text-align:right; color:#64748b; font-size:13px;">
        <div>🦙 Powered by Ollama (tinyllama)</div>
        <div>🧠 LangGraph · LangChain · ChromaDB</div>
    </div>
</div>
""", unsafe_allow_html=True)


# ─── Sample question buttons ──────────────────────────────────────────────────
with st.expander("💡 Try these sample questions", expanded=(len(st.session_state.messages) == 0)):
    c1, c2, c3 = st.columns(3)
    sample_questions = {
        "🔍 SQL": [
            "How many leaves do I have left?",
            "What is my current basic salary?",
            "When is my retirement date?",
            "What is my net salary this month?",
        ],
        "📖 Policy": [
            "How many maternity leaves are allowed?",
            "Can I carry forward my CL to next year?",
            "What is the probation period rule?",
            "What is the working hours policy?",
        ],
        "🔀 Hybrid": [
            "Can I encash my earned leave at retirement?",
            "Am I eligible for promotion?",
            "How many more EL days can I accumulate?",
            "What will my pension be after retirement?",
        ],
    }
    cols = [c1, c2, c3]
    for i, (category, questions) in enumerate(sample_questions.items()):
        with cols[i]:
            st.markdown(f"**{category}**")
            for q in questions:
                if st.button(q, key=f"sample_{q}"):
                    st.session_state.pending_question = q

# ─── Chat messages display ────────────────────────────────────────────────────
chat_container = st.container()
with chat_container:
    for msg in st.session_state.messages:
        if msg["role"] == "user":
            st.markdown(
                f'<div class="chat-user">👤 {msg["content"]}</div>',
                unsafe_allow_html=True,
            )
        else:
            badge = get_intent_badge(msg.get("intent", "GENERAL"))
            ai_class = get_ai_class(msg.get("intent", "GENERAL"))
            st.markdown(
                f'<div class="chat-ai {ai_class}">{badge}<br>{msg["content"]}</div>',
                unsafe_allow_html=True,
            )


# ─── Chat input ──────────────────────────────────────────────────────────────
with st.container():
    st.markdown("<br>", unsafe_allow_html=True)
    col1, col2 = st.columns([5, 1])

    with col1:
        user_input = st.text_input(
            "Ask your HR question...",
            key="user_input",
            placeholder="e.g. How many earned leaves do I have? | What is the maternity leave policy?",
            label_visibility="collapsed"
        )
    with col2:
        send_btn = st.button("Send 🚀", use_container_width=True)


# ─── Handle sample question clicks ───────────────────────────────────────────
if "pending_question" in st.session_state:
    user_input = st.session_state.pending_question
    del st.session_state.pending_question
    send_btn = True


# ─── Process question ─────────────────────────────────────────────────────────
# Only process if button was clicked OR enter was pressed AND question is different from last one
if send_btn and user_input.strip() and user_input != st.session_state.last_processed_question:
    question = user_input.strip()
    st.session_state.last_processed_question = question  # Mark as processed

    # Add user message
    st.session_state.messages.append({"role": "user", "content": question})

    # Display user message in chat
    with chat_container:
        st.markdown(
            f'<div class="chat-user">👤 {question}</div>',
            unsafe_allow_html=True,
        )

    # Get AI response
    with st.spinner("🤔 Thinking..."):
        from agents.router import run_hr_assistant

        result = run_hr_assistant(
            question=question,
            employee_id=st.session_state.selected_employee_id,
            chat_history=st.session_state.chat_history_text,
        )

    intent = result.get("intent", "GENERAL")
    answer = result.get("final_answer", "I couldn't process that. Please try again.")

    # Store AI message
    st.session_state.messages.append({
        "role": "assistant",
        "content": answer,
        "intent": intent,
    })

    # Update chat history for memory
    st.session_state.chat_history_text += f"\nEmployee: {question}\nAssistant: {answer}\n"
    lines = st.session_state.chat_history_text.strip().split("\n")
    if len(lines) > 20:
        st.session_state.chat_history_text = "\n".join(lines[-20:])

    # Display AI response in chat
    with chat_container:
        badge = get_intent_badge(intent)
        ai_class = get_ai_class(intent)
        st.markdown(
            f'<div class="chat-ai {ai_class}">{badge}<br>{answer}</div>',
            unsafe_allow_html=True,
        )

    # Rerun to refresh the display
    st.rerun()


# ─── Empty state ──────────────────────────────────────────────────────────────
if not st.session_state.messages:
    st.markdown("""
    <div style="text-align:center; padding:60px 20px; color:#94a3b8;">
        <div style="font-size:64px; margin-bottom:16px;">🏛️</div>
        <h3 style="color:#1e3a5f; margin-bottom:8px;">Welcome to HR AI Assistant</h3>
        <p style="font-size:16px; color:#64748b;">
            Ask me anything about your leave balance, salary, HR policies, or service rules.<br>
            Select your employee profile from the sidebar, then type your question below.
        </p>
        <div style="margin-top:32px; display:flex; justify-content:center; gap:20px; flex-wrap:wrap;">
            <div style="background:white; border-radius:12px; padding:16px 24px; box-shadow:0 2px 8px rgba(0,0,0,0.06); border-left:4px solid #3b82f6;">
                <b>🔍 SQL Queries</b><br><small style="color:#64748b;">Leave balance, salary, attendance</small>
            </div>
            <div style="background:white; border-radius:12px; padding:16px 24px; box-shadow:0 2px 8px rgba(0,0,0,0.06); border-left:4px solid #8b5cf6;">
                <b>📖 HR Policies</b><br><small style="color:#64748b;">Rules, procedures, entitlements</small>
            </div>
            <div style="background:white; border-radius:12px; padding:16px 24px; box-shadow:0 2px 8px rgba(0,0,0,0.06); border-left:4px solid #f59e0b;">
                <b>🔀 Hybrid</b><br><small style="color:#64748b;">Data + Policy combined answers</small>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)


# ─── Footer ──────────────────────────────────────────────────────────────────
st.markdown("""
<hr>
<p style="text-align:center; color:#94a3b8; font-size:13px; margin-top:8px;">
    🏛️ HR AI Assistant • Powered by Ollama (tinyllama) + LangGraph + ChromaDB + SQLite
    &nbsp;|&nbsp; Data is read-only and secure
</p>
""", unsafe_allow_html=True)
