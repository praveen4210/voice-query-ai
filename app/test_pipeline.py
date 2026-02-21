from models.text2sql_model import nl_to_sql
from app.db_utils import run_query

def test_query(nl_query):
    print("🗣 NL Query:", nl_query)
    sql_query = nl_to_sql(nl_query)
    print("🔎 Generated SQL:", sql_query)
    result = run_query(sql_query)
    print("📊 Result:", result)
    print("-" * 50)

if __name__ == "__main__":
    # Some test queries
    test_query("Show all employees")
    test_query("Get names of employees")
    test_query("List employees in IT department")
    test_query("Show employees with salary greater than 70000")
    test_query("Find average salary")
