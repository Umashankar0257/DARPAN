# Imports
from agents.router import classify_intent, run_hr_assistant
from agents.sql_agent import query_hr_database
from agents.rag_agent import query_hr_policies

def test_router():
    print("\n--- Testing Router ---")
    questions = [
        "How many leaves do I have left?",
        "What is the maternity leave policy?",
        "Am I eligible for promotion?",
        "Hello!"
    ]
    for q in questions:
        state = {"question": q, "employee_id": 1}
        result = classify_intent(state)
        print(f"Q: {q}")
        print(f"Intent classified as: {result['intent']}")

def test_sql():
    print("\n--- Testing SQL Agent ---")
    q = "How many leaves do I have left?"
    res = query_hr_database(q, 1)
    print(f"Q: {q}")
    print(f"Result: {res}")

def test_rag():
    print("\n--- Testing RAG Agent ---")
    q = "How many maternity leaves are allowed?"
    res = query_hr_policies(q)
    print(f"Q: {q}")
    print(f"Result: {res}")

if __name__ == "__main__":
    test_router()
    test_sql()
    test_rag()
