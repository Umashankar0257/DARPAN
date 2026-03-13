#!/usr/bin/env python
"""
Test the complete HR AI Assistant application
"""
import sys
import os
import io

if sys.stdout.encoding != 'utf-8':
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

sys.path.insert(0, os.path.dirname(__file__))

print("=" * 80)
print("TESTING HR AI ASSISTANT")
print("=" * 80)

# TEST 1: Database check
print("\n[TEST 1] Database - Check all employees and their data")
import sqlite3
db_path = os.path.join(os.path.dirname(__file__), "database", "hr.db")
conn = sqlite3.connect(db_path)
conn.row_factory = sqlite3.Row
cursor = conn.cursor()

cursor.execute("SELECT employee_id, name, designation FROM employees LIMIT 3")
rows = cursor.fetchall()
print(f"  Employees in DB: {len(rows)} shown")
for row in rows:
    print(f"    - EMP{row['employee_id']:03d}: {row['name']} ({row['designation']})")

cursor.execute("SELECT employee_id, casual_leave, earned_leave FROM leave_balance WHERE year=2026 LIMIT 3")
leaves = cursor.fetchall()
print(f"  Leave balances in DB:")
for row in leaves:
    print(f"    - EMP{row['employee_id']:03d}: CL={row['casual_leave']}, EL={row['earned_leave']}")

conn.close()

# TEST 2: SQL Agent
print("\n[TEST 2] SQL Agent - Test with different employee IDs")
from agents.sql_agent import query_hr_database

for emp_id in [1, 2, 3]:
    print(f"\n  Testing Employee ID {emp_id}:")
    answer = query_hr_database("How many leaves do I have?", emp_id)
    print(f"  Answer: {answer[:100]}...")

# TEST 3: RAG Agent
print("\n[TEST 3] RAG Agent - Policy questions")
from agents.rag_agent import query_hr_policies

answer = query_hr_policies("What is the maternity leave policy?")
print(f"  Policy Answer: {answer[:100]}...")

# TEST 4: Intent Router
print("\n[TEST 4] Router - Intent classification")
from agents.router import run_hr_assistant

test_questions = [
    ("How many leaves do I have?", "SQL"),
    ("What is the maternity leave policy?", "POLICY"),
    ("Can I encash my leaves?", "HYBRID"),
    ("Hello!", "GENERAL"),
]

for question, expected_intent in test_questions:
    result = run_hr_assistant(question, employee_id=1)
    intent = result.get("intent", "UNKNOWN")
    answer = result.get("final_answer", "No answer")[:50]
    status = "✓" if intent == expected_intent else "✗"
    print(f"  {status} Q: '{question}'")
    print(f"      Expected: {expected_intent}, Got: {intent}")
    print(f"      Answer: {answer}...")

print("\n" + "=" * 80)
print("✅ TESTING COMPLETE")
print("=" * 80)
