
import sqlite3

# Connect to database
conn = sqlite3.connect("employee.db")

queries = [
    ("1. Average Salary by Department",
     "SELECT Department, AVG(MonthlyIncome) FROM employee GROUP BY Department"),

    ("2. Highest Salary by Department",
     "SELECT Department, MAX(MonthlyIncome) FROM employee GROUP BY Department"),

    ("3. Minimum and Maximum Salary",
     "SELECT MIN(MonthlyIncome), MAX(MonthlyIncome) FROM employee"),

    ("4. Average Salary by Job Role",
     "SELECT JobRole, AVG(MonthlyIncome) FROM employee GROUP BY JobRole"),

    ("5. Experience-wise Salary",
     "SELECT TotalWorkingYears, AVG(MonthlyIncome) FROM employee GROUP BY TotalWorkingYears ORDER BY TotalWorkingYears"),

    ("6. Employee Count by Department",
     "SELECT Department, COUNT(*) FROM employee GROUP BY Department"),

    ("7. Average Salary by Job Level",
     "SELECT JobLevel, AVG(MonthlyIncome) FROM employee GROUP BY JobLevel"),

    ("8. Top 10 Highest Paid Employees",
     "SELECT EmployeeNumber, MonthlyIncome, Department, JobRole FROM employee ORDER BY MonthlyIncome DESC LIMIT 10"),

    ("9. Employee Count by Job Role",
     "SELECT JobRole, COUNT(*) FROM employee GROUP BY JobRole")
]

for title, query in queries:
    print("\n", title)
    print("-" * 50)

    cursor = conn.execute(query)

    for row in cursor.fetchall():
        print(row)

conn.close()

print("\nALL SQL QUERIES EXECUTED SUCCESSFULLY!")
