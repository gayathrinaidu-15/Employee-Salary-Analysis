
import pandas as pd
import sqlite3

# 1. Load cleaned dataset
df = pd.read_csv("dataset/cleaned_data.csv")

# 2. Create SQLite database
conn = sqlite3.connect("employee.db")

# 3. Insert records into employee table
df.to_sql("employee", conn, if_exists="replace", index=False)

# 4. Verify inserted records
cursor = conn.cursor()

cursor.execute("SELECT COUNT(*) FROM employee")
total = cursor.fetchone()[0]

print("DATABASE CREATED SUCCESSFULLY!")
print("Total employees inserted:", total)

# 5. Display first 5 records
cursor.execute("SELECT * FROM employee LIMIT 5")

records = cursor.fetchall()

print("\nFIRST 5 EMPLOYEE RECORDS:")
for record in records:
    print(record)

# 6. Close database connection
conn.close()

print("\nDATABASE VERIFICATION COMPLETED!")
