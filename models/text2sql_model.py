# models/text2sql_model.py

def nl_to_sql(nl_query: str) -> str:
    """
    Convert natural language to SQL (improved rule-based mapping)
    """
    nl_query = nl_query.lower().strip()

    # Handle basic intents
    if "employee" in nl_query or "employees" in nl_query:
        if "it" in nl_query and "department" in nl_query:
            return "SELECT * FROM employees WHERE department='IT';"
        elif "hr" in nl_query:
            return "SELECT * FROM employees WHERE department='HR';"
        elif "finance" in nl_query:
            return "SELECT * FROM employees WHERE department='Finance';"
        elif "marketing" in nl_query:
            return "SELECT * FROM employees WHERE department='Marketing';"
        elif "salary" in nl_query and ("above" in nl_query or "greater" in nl_query):
            try:
                # Extract salary number (first numeric word)
                amount = [int(s) for s in nl_query.split() if s.isdigit()][0]
                return f"SELECT * FROM employees WHERE salary > {amount};"
            except:
                return "SELECT * FROM employees;"
        else:
            return "SELECT * FROM employees;"

    elif "average salary" in nl_query:
        return "SELECT AVG(salary) FROM employees;"

    elif "table" in nl_query:
        return "SELECT * FROM employees;"

    else:
        return None
