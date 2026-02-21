# db_utils.py
import sqlite3

DB_PATH = "data/company.db"

def run_query(query):
    """Runs a SQL query and returns the results"""
    try:
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        cursor.execute(query)
        rows = cursor.fetchall()
        conn.close()
        return rows
    except Exception as e:
        return f"❌ Error: {str(e)}"
