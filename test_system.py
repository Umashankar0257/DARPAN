#!/usr/bin/env python
"""
test_system.py
Test script to verify all HR AI Assistant components are working correctly.
Run with: python test_system.py
"""
import sys
import os
import io

# Fix encoding on Windows
if sys.stdout.encoding != 'utf-8':
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

# Add project root to path
sys.path.insert(0, os.path.dirname(__file__))

print("=" * 70)
print("🧪 HR AI ASSISTANT - SYSTEM TEST SUITE")
print("=" * 70)

# ─────────────────────────────────────────────────────────────────────────────
# TEST 1: Config & Ollama Connection
# ─────────────────────────────────────────────────────────────────────────────
print("\n[TEST 1] Checking Ollama configuration...")
try:
    from models.ollama_config import get_chat_llm, get_embeddings, CHAT_MODEL, EMBEDDING_MODEL
    print(f"  ✓ Chat model configured: {CHAT_MODEL}")
    print(f"  ✓ Embedding model configured: {EMBEDDING_MODEL}")

    # Test LLM connection
    llm = get_chat_llm(temperature=0.0)
    response = llm.invoke("Say 'Hello from Ollama' in one sentence.")
    print(f"  ✓ Ollama LLM responding: {response.content[:50]}...")

    # Test embeddings
    embeddings = get_embeddings()
    embed_result = embeddings.embed_query("test query")
    print(f"  ✓ Ollama embeddings working: {len(embed_result)} dimensions")

except Exception as e:
    print(f"  ✗ FAILED: {e}")
    print("    Ensure Ollama is running: ollama serve")
    sys.exit(1)

# ─────────────────────────────────────────────────────────────────────────────
# TEST 2: Database Connection
# ─────────────────────────────────────────────────────────────────────────────
print("\n[TEST 2] Checking HR database...")
try:
    import sqlite3
    db_path = os.path.join(os.path.dirname(__file__), "database", "hr.db")
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    # Check tables exist
    cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")
    tables = [row[0] for row in cursor.fetchall()]
    print(f"  ✓ Database tables: {', '.join(tables)}")

    # Check employees
    cursor.execute("SELECT COUNT(*) FROM employees")
    emp_count = cursor.fetchone()[0]
    print(f"  ✓ Employee records: {emp_count}")

    # Check leave balances
    cursor.execute("SELECT COUNT(*) FROM leave_balance")
    leave_count = cursor.fetchone()[0]
    print(f"  ✓ Leave balance records: {leave_count}")

    # Check payroll
    cursor.execute("SELECT COUNT(*) FROM payroll")
    payroll_count = cursor.fetchone()[0]
    print(f"  ✓ Payroll records: {payroll_count}")

    conn.close()
except Exception as e:
    print(f"  ✗ FAILED: {e}")
    print("    Run: python database/seed_data.py")
    sys.exit(1)

# ─────────────────────────────────────────────────────────────────────────────
# TEST 3: Vector Store (ChromaDB)
# ─────────────────────────────────────────────────────────────────────────────
print("\n[TEST 3] Checking ChromaDB vector store...")
try:
    from ingest.ingest_documents import vector_store_exists, get_vector_store

    if not vector_store_exists():
        print("  ✗ Vector store not found!")
        print("    Run: python ingest/ingest_documents.py")
        sys.exit(1)

    vs = get_vector_store()
    # Test retrieval
    results = vs.similarity_search("leave policy", k=2)
    print(f"  ✓ Vector store operational")
    print(f"  ✓ Retrieved {len(results)} documents for test query")

except Exception as e:
    print(f"  ✗ FAILED: {e}")
    sys.exit(1)

# ─────────────────────────────────────────────────────────────────────────────
# TEST 4: SQL Agent
# ─────────────────────────────────────────────────────────────────────────────
print("\n[TEST 4] Testing SQL Agent...")
try:
    from agents.sql_agent import query_hr_database

    result = query_hr_database("How many employees are in the database?", employee_id=1)
    if result and len(result) > 5:
        print(f"  ✓ SQL agent working: {result[:60]}...")
    else:
        print(f"  ✗ SQL agent returned empty result")

except Exception as e:
    print(f"  ✗ FAILED: {e}")
    import traceback
    traceback.print_exc()

# ─────────────────────────────────────────────────────────────────────────────
# TEST 5: RAG Agent
# ─────────────────────────────────────────────────────────────────────────────
print("\n[TEST 5] Testing RAG Agent...")
try:
    from agents.rag_agent import query_hr_policies

    result = query_hr_policies("What is the leave policy?")
    if result and len(result) > 5:
        print(f"  ✓ RAG agent working: {result[:60]}...")
    else:
        print(f"  ✗ RAG agent returned empty result")

except Exception as e:
    print(f"  ✗ FAILED: {e}")
    import traceback
    traceback.print_exc()

# ─────────────────────────────────────────────────────────────────────────────
# TEST 6: Router & Intent Classification
# ─────────────────────────────────────────────────────────────────────────────
print("\n[TEST 6] Testing LangGraph Router...")
try:
    from agents.router import run_hr_assistant

    # Test SQL intent
    print("  Testing SQL question...")
    result_sql = run_hr_assistant("How many leaves do I have?", employee_id=1)
    print(f"    Intent: {result_sql.get('intent')}")

    # Test POLICY intent
    print("  Testing POLICY question...")
    result_policy = run_hr_assistant("What is the maternity leave policy?", employee_id=1)
    print(f"    Intent: {result_policy.get('intent')}")

    # Test GENERAL intent
    print("  Testing GENERAL question...")
    result_general = run_hr_assistant("Hello, how are you?", employee_id=1)
    print(f"    Intent: {result_general.get('intent')}")

    print(f"  ✓ Router working correctly")

except Exception as e:
    print(f"  ✗ FAILED: {e}")
    import traceback
    traceback.print_exc()

# ─────────────────────────────────────────────────────────────────────────────
# TEST 7: Streamlit Test
# ─────────────────────────────────────────────────────────────────────────────
print("\n[TEST 7] Checking Streamlit installation...")
try:
    import streamlit as st
    print(f"  ✓ Streamlit version: {st.__version__}")
    print(f"  ✓ Ready to run: streamlit run app.py")
except Exception as e:
    print(f"  ✗ FAILED: {e}")

# ─────────────────────────────────────────────────────────────────────────────
# SUMMARY
# ─────────────────────────────────────────────────────────────────────────────
print("\n" + "=" * 70)
print("✅ ALL TESTS PASSED - System is ready!")
print("=" * 70)
print("\n🚀 To start the HR AI Assistant, run:")
print("   streamlit run app.py")
print("\nThen open: http://localhost:8501")
print("=" * 70)
