
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Load cleaned dataset
df = pd.read_csv("dataset/cleaned_data.csv")

# Create charts folder
os.makedirs("charts", exist_ok=True)

sns.set_theme(style="whitegrid")

# 1. Department-wise Salary
data = df.groupby("Department")["MonthlyIncome"].mean().reset_index()

plt.figure(figsize=(9, 5))
sns.barplot(data=data, x="Department", y="MonthlyIncome")
plt.title("Department-wise Average Salary")
plt.ylabel("Average Salary")
plt.tight_layout()
plt.savefig("charts/department_salary.png")
plt.close()

# 2. Experience vs Salary
data = df.groupby("TotalWorkingYears")["MonthlyIncome"].mean().reset_index()

plt.figure(figsize=(10, 5))
sns.lineplot(data=data, x="TotalWorkingYears", y="MonthlyIncome", marker="o")
plt.title("Experience vs Average Salary")
plt.xlabel("Total Working Years")
plt.ylabel("Average Salary")
plt.tight_layout()
plt.savefig("charts/experience_salary.png")
plt.close()

# 3. Job Role-wise Salary
data = df.groupby("JobRole")["MonthlyIncome"].mean().reset_index()

plt.figure(figsize=(11, 5))
sns.barplot(data=data, x="JobRole", y="MonthlyIncome")
plt.title("Job Role-wise Average Salary")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("charts/jobrole_salary.png")
plt.close()

# 4. Salary Distribution
plt.figure(figsize=(9, 5))
sns.histplot(data=df, x="MonthlyIncome", kde=True)
plt.title("Salary Distribution")
plt.xlabel("Monthly Income")
plt.tight_layout()
plt.savefig("charts/salary_distribution.png")
plt.close()

# 5. Job Level-wise Salary
data = df.groupby("JobLevel")["MonthlyIncome"].mean().reset_index()

plt.figure(figsize=(9, 5))
sns.barplot(data=data, x="JobLevel", y="MonthlyIncome")
plt.title("Job Level-wise Average Salary")
plt.xlabel("Job Level")
plt.tight_layout()
plt.savefig("charts/joblevel_salary.png")
plt.close()

print("All 5 charts created successfully!")
