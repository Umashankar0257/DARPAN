"""
agents/sql_agent.py - FAST VERSION
Direct database queries without LLM overhead
"""
import os
import sqlite3
from utils.guardrails import fallback_response

DB_PATH = os.path.join(os.path.dirname(__file__), "..", "database", "hr.db")

def query_hr_database(question: str, employee_id: int = 1) -> str:
    """
    Query HR database directly - returns formatted employee data.
    Fast response without LLM processing.
    """
    question_lower = question.lower()

    try:
        conn = sqlite3.connect(DB_PATH)
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()

        # ──────────────────── LEAVES QUERY ───────────────────────
        if any(word in question_lower for word in ["leave", "cl", "el", "hpl", "casual", "earned"]):
            cursor.execute("""
                SELECT casual_leave, earned_leave, half_pay_leave, medical_leave, maternity_leave
                FROM leave_balance
                WHERE employee_id=? AND year=2026
            """, (employee_id,))
            row = cursor.fetchone()
            if row:
                conn.close()
                return (
                    f"Your current leave balance for 2026:\n"
                    f"• Casual Leave (CL): {row['casual_leave']} days\n"
                    f"• Earned Leave (EL): {row['earned_leave']} days\n"
                    f"• Half-Pay Leave (HPL): {row['half_pay_leave']} days\n"
                    f"• Medical Leave: {row['medical_leave']} days\n"
                    f"• Maternity Leave: {row['maternity_leave']} days"
                )

        # ──────────────────── SALARY QUERY ───────────────────────
        if any(word in question_lower for word in ["salary", "pay", "basic", "net", "gross", "hra", "da"]):
            cursor.execute("""
                SELECT basic_salary, da, hra, ta, gross_salary, net_salary
                FROM payroll
                WHERE employee_id=? AND pay_month='2026-03'
            """, (employee_id,))
            row = cursor.fetchone()
            if row:
                conn.close()
                return (
                    f"Your payroll details for March 2026:\n"
                    f"• Basic Salary: ₹{row['basic_salary']:,.0f}\n"
                    f"• DA (Dearness Allowance): ₹{row['da']:,.0f}\n"
                    f"• HRA (House Rent Allowance): ₹{row['hra']:,.0f}\n"
                    f"• TA (Travel Allowance): ₹{row['ta']:,.0f}\n"
                    f"• Gross Salary: ₹{row['gross_salary']:,.0f}\n"
                    f"• Net Salary: ₹{row['net_salary']:,.0f}"
                )

        # ──────────────────── RETIREMENT QUERY ───────────────────────
        if any(word in question_lower for word in ["retirement", "retire", "retire date", "when"]):
            cursor.execute("""
                SELECT retirement_date
                FROM employees
                WHERE employee_id=?
            """, (employee_id,))
            row = cursor.fetchone()
            if row:
                conn.close()
                return f"Your retirement date is: {row['retirement_date']}"

        # ──────────────────── EMPLOYEE INFO QUERY ───────────────────────
        if any(word in question_lower for word in ["designation", "department", "joined", "joining date", "section", "division"]):
            cursor.execute("""
                SELECT designation, department, division, section, date_of_joining
                FROM employees
                WHERE employee_id=?
            """, (employee_id,))
            row = cursor.fetchone()
            if row:
                conn.close()
                return (
                    f"Your employee information:\n"
                    f"• Designation: {row['designation']}\n"
                    f"• Department: {row['department']}\n"
                    f"• Division: {row['division']}\n"
                    f"• Section: {row['section']}\n"
                    f"• Date of Joining: {row['date_of_joining']}"
                )

        # ──────────────────── ATTENDANCE QUERY ───────────────────────
        if any(word in question_lower for word in ["attendance", "present", "leave day"]):
            cursor.execute("""
                SELECT COUNT(*) as present_days
                FROM attendance
                WHERE employee_id=? AND status='Present' AND attendance_date LIKE '2026-03%'
            """, (employee_id,))
            row = cursor.fetchone()
            if row:
                conn.close()
                return f"Your attendance for March 2026: {row['present_days']} days present"

        conn.close()
        return "I couldn't find that specific information in the database. Please ask about: leave balance, salary, retirement date, designation, or attendance."

    except Exception as e:
        print(f"[SQL Error] {e}")
        return fallback_response("sql")


def get_db_schema_info() -> str:
    """Return readable schema info."""
    return "HR Database ready with: employees, leave_balance, payroll, attendance tables"
