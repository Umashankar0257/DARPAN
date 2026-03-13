
import traceback
import sys
import os

# Add current dir to sys.path
sys.path.insert(0, os.getcwd())

print(f"PYTHONPATH: {sys.path[:3]}")

try:
    print("Attempting to import agents.sql_agent...")
    import agents.sql_agent
    print("Successfully imported agents.sql_agent")
    print(f"Names in agents.sql_agent: {dir(agents.sql_agent)}")
    if hasattr(agents.sql_agent, 'query_hr_database'):
        print("✅ query_hr_database FOUND")
    else:
        print("❌ query_hr_database NOT FOUND")
except Exception:
    print("❌ Import FAILED")
    traceback.print_exc()
