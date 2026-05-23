def generate_sql(query, schema):

    query = query.lower()

    # SHOW ALL
    if "all employees" in query:
        return "SELECT * FROM employees;"

    # CITY FILTER
    elif "bangalore" in query:
        return "SELECT * FROM employees WHERE city='Bangalore';"

    elif "chennai" in query:
        return "SELECT * FROM employees WHERE city='Chennai';"

    elif "hyderabad" in query:
        return "SELECT * FROM employees WHERE city='Hyderabad';"

    # DEPARTMENT
    elif "engineering" in query:
        return "SELECT * FROM employees WHERE department='Engineering';"

    elif "hr" in query:
        return "SELECT * FROM employees WHERE department='HR';"

    elif "sales" in query:
        return "SELECT * FROM employees WHERE department='Sales';"

    # COUNT
    elif "count" in query:
        return "SELECT COUNT(*) AS total_employees FROM employees;"

    # HIGHEST SALARY
    elif "highest salary" in query:
        return "SELECT * FROM employees ORDER BY salary DESC LIMIT 1;"

    # ACTIVE EMPLOYEES
    elif "active" in query:
        return "SELECT * FROM employees WHERE status='Active';"

    # NAME SEARCH
    elif "arun" in query:
        return "SELECT * FROM employees WHERE name LIKE '%Arun%';"

    elif "priya" in query:
        return "SELECT * FROM employees WHERE name LIKE '%Priya%';"

    elif "rahul" in query:
        return "SELECT * FROM employees WHERE name LIKE '%Rahul%';"

    # DEFAULT
    return "SELECT * FROM employees;"