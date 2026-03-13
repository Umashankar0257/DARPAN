"""
agents/router.py - FAST VERSION
Rule-based routing without LLM overhead for instant responses
"""
import os
import sys
from typing import TypedDict

# ─── State definition ─────────────────────────────────────────────────────────
class HRState(TypedDict):
    question: str
    employee_id: int
    intent: str
    final_answer: str
    chat_history: str


def classify_intent_fast(question: str) -> str:
    """
    Fast rule-based intent classification (no LLM needed).
    Returns: SQL, POLICY, HYBRID, or GENERAL
    """
    question_lower = question.lower()

    # SQL Keywords - Personal employee data
    sql_keywords = [
        "how many leave", "how many casual", "how many earned",
        "my leave", "my salary", "my net salary", "my basic salary",
        "my retirement", "retirement date", "when do i retire",
        "my attendance", "my designation", "my department",
        "date of joining", "joined", "basic salary", "gross salary",
        "pf deduction", "how much salary", "salary", "payroll",
        "my net", "my gross", "my check"
    ]

    # POLICY Keywords - HR rules and procedures
    policy_keywords = [
        "policy", "rule", "procedure", "probation", "encash",
        "maternity leave", "medical leave", "casual leave policy",
        "earned leave policy", "carry forward", "promotion",
        "transfer", "suspension", "termination", "gratuity",
        "pension", "working hours", "overtime", "attendance policy",
        "leave encashment", "service rules", "hours of work",
        "retirement benefits", "benefits", "retirement rules",
        "leave rules", "leave policy", "service conditions"
    ]

    # HYBRID Keywords - combining data + policy
    hybrid_keywords = [
        "can i encash", "can i get", "can i carry", "can i transfer",
        "am i eligible", "will i get", "how many more", "will my",
        "after retirement", "at retirement", "eligible for"
    ]

    # Check for HYBRID first (most specific)
    for keyword in hybrid_keywords:
        if keyword in question_lower:
            return "HYBRID"

    # Check for POLICY
    for keyword in policy_keywords:
        if keyword in question_lower:
            return "POLICY"

    # Check for SQL (personal data)
    for keyword in sql_keywords:
        if keyword in question_lower:
            return "SQL"

    # Default to GENERAL
    return "GENERAL"


def run_hr_assistant(question: str, employee_id: int = 1, chat_history: str = "") -> dict:
    """
    Main entry point: Fast routing without LLM overhead.
    """
    # Fast intent classification (no LLM)
    intent = classify_intent_fast(question)

    # Route to appropriate agent
    if intent == "SQL":
        from agents.sql_agent import query_hr_database
        final_answer = query_hr_database(question, employee_id)

    elif intent == "POLICY":
        from agents.rag_agent import query_hr_policies
        final_answer = query_hr_policies(question)

    elif intent == "HYBRID":
        from agents.sql_agent import query_hr_database
        from agents.rag_agent import query_hr_policies

        # Get both SQL and RAG results
        sql_result = query_hr_database(question, employee_id)
        policy_result = query_hr_policies(question)

        # Simple merge (no LLM)
        if sql_result and policy_result:
            final_answer = f"{sql_result}\n\nAlso: {policy_result}"
        elif sql_result:
            final_answer = sql_result
        else:
            final_answer = policy_result

    else:  # GENERAL
        from models.ollama_config import get_chat_llm
        llm = get_chat_llm(temperature=0.3)
        prompt = f"""You are a helpful HR assistant. Answer the employee's question briefly.

Q: {question}
A:"""
        try:
            response = llm.invoke(prompt)
            final_answer = response.content.strip() if response.content else "I'm your HR assistant. How can I help?"
            # Ensure we don't return empty or template text
            if not final_answer or "Your response" in final_answer or len(final_answer) < 5:
                final_answer = f"I can help with HR questions about leaves, salary, policies, and retirement. Could you be more specific about: {question}?"
        except Exception as e:
            print(f"[GENERAL Chat Error] {e}")
            final_answer = f"I can help with HR questions. Could you tell me more about: {question}?"

    return {
        "question": question,
        "employee_id": employee_id,
        "intent": intent,
        "final_answer": final_answer,
        "chat_history": chat_history,
    }
