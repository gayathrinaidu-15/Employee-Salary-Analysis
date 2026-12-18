
import sqlite3

# 1. Connect to SQLite database
def get_connection():
    conn = sqlite3.connect("employee.db")
    conn.row_factory = sqlite3.Row
    return conn


# 2. Retrieve employee records
def get_employee_records():
    conn = get_connection()

    cursor = conn.execute("SELECT * FROM employee")
    records = [dict(row) for row in cursor.fetchall()]

    conn.close()
    return records


# 3. Calculate salary statistics
def get_salary_statistics():
    conn = get_connection()

    query = """
    SELECT
        COUNT(*) AS total_employees,
        ROUND(AVG(MonthlyIncome), 2) AS average_salary,
        MAX(MonthlyIncome) AS highest_salary,
        MIN(MonthlyIncome) AS lowest_salary
    FROM employee
    """

    result = dict(conn.execute(query).fetchone())

    conn.close()
    return result


# 4. Retrieve SQL insights
def get_sql_insights():
    conn = get_connection()

    insights = {}

    queries = {
        "department_salary":
        """SELECT Department, ROUND(AVG(MonthlyIncome), 2) AS AverageSalary
        FROM employee GROUP BY Department""",

        "highest_salary_department":
        """SELECT Department, MAX(MonthlyIncome) AS HighestSalary
        FROM employee GROUP BY Department""",

        "jobrole_salary":
        """SELECT JobRole, ROUND(AVG(MonthlyIncome), 2) AS AverageSalary
        FROM employee GROUP BY JobRole""",

        "experience_salary":
        """SELECT TotalWorkingYears, ROUND(AVG(MonthlyIncome), 2) AS AverageSalary
        FROM employee GROUP BY TotalWorkingYears ORDER BY TotalWorkingYears""",

        "department_count":
        """SELECT Department, COUNT(*) AS EmployeeCount
        FROM employee GROUP BY Department""",

        "joblevel_salary":
        """SELECT JobLevel, ROUND(AVG(MonthlyIncome), 2) AS AverageSalary
        FROM employee GROUP BY JobLevel""",

        "top_10_employees":
        """SELECT EmployeeNumber, MonthlyIncome, Department, JobRole
        FROM employee ORDER BY MonthlyIncome DESC LIMIT 10"""
    }

    for name, query in queries.items():
        cursor = conn.execute(query)
        insights[name] = [dict(row) for row in cursor.fetchall()]

    conn.close()
    return insights


# 5. Test backend
if __name__ == "__main__":

    print("BACKEND STARTED SUCCESSFULLY!")

    print("\nSALARY STATISTICS:")
    print(get_salary_statistics())

    print("\nTOTAL EMPLOYEE RECORDS:")
    print(len(get_employee_records()))

    print("\nSQL INSIGHTS:")
    print(get_sql_insights())

    print("\nBACKEND EXECUTION COMPLETED!")
