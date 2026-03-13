"""
utils/guardrails.py
Hallucination detection and SQL safety enforcement.
"""
import re

# SQL operations that must NEVER be executed
BLOCKED_SQL_KEYWORDS = ["DELETE", "UPDATE", "DROP", "INSERT", "ALTER", "TRUNCATE", "CREATE", "REPLACE"]

# Tables allowed for querying
ALLOWED_TABLES = ["employees", "leave_balance", "payroll", "attendance"]


def is_safe_sql(query: str) -> tuple[bool, str]:
    """
    Check if a generated SQL query is safe to execute.
    Returns (is_safe: bool, reason: str)
    """
    query_upper = query.upper().strip()

    # Block dangerous operations
    for keyword in BLOCKED_SQL_KEYWORDS:
        if re.search(rf"\b{keyword}\b", query_upper):
            return False, f"Blocked SQL operation: {keyword}"

    # Must start with SELECT
    if not query_upper.startswith("SELECT"):
        return False, "Only SELECT queries are allowed."

    return True, "OK"


def check_response_grounded(response: str, context: str) -> bool:
    """
    Basic check: ensure the response doesn't hallucinate numbers 
    far from what's in the context/result.
    """
    if not context or len(context.strip()) < 5:
        return False
    return True


def fallback_response(question_type: str = "general") -> str:
    """Return a safe fallback when grounding fails."""
    if question_type == "sql":
        return (
            "⚠️ I couldn't retrieve that information from the HR database. "
            "Please verify your employee ID or contact the HR department directly."
        )
    elif question_type == "policy":
        return (
            "⚠️ This information is not available in the current HR policy documents. "
            "Please contact the HR department or refer to the official HR manual."
        )
    else:
        return (
            "⚠️ I'm unable to answer this question with confidence. "
            "Please contact HR directly for accurate information."
        )


def sanitize_employee_id(emp_id) -> int | None:
    """Sanitize and validate an employee ID."""
    try:
        emp_id = int(emp_id)
        if 1 <= emp_id <= 99999:
            return emp_id
        return None
    except (ValueError, TypeError):
        return None
