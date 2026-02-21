# app/main.py

from models.speech_to_text import speech_to_text
from models.text2sql_model import nl_to_sql
from app.db_utils import run_query

def main():
    # Step 1: Convert speech to text
    nl_query = speech_to_text()
    if not nl_query:
        print("❌ No query captured. Exiting.")
        return

    # Step 2: Convert text to SQL
    sql_query = nl_to_sql(nl_query)
    if not sql_query:
        print("❌ Could not generate a valid SQL query.")
        return

    print("🔎 Generated SQL:", sql_query)

    # Step 3: Execute SQL and print result
    result = run_query(sql_query)
    print("📊 Query Result:")
    print(result)

if __name__ == "__main__":
    main()
