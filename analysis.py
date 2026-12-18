
import pandas as pd

df = pd.read_csv("cleaned_salary.csv")

print("SALARY ANALYSIS")
print("--------------------")

print("Total Employees:", len(df))

print("Average Salary:", df["Salary"].mean())

print("Highest Salary:", df["Salary"].max())

print("Lowest Salary:", df["Salary"].min())

print("\nDepartment-wise Average Salary:")
print(df.groupby("Department")["Salary"].mean())

print("\nJob Role-wise Average Salary:")
print(df.groupby("JobRole")["Salary"].mean())

print("\nExperience-wise Average Salary:")
print(df.groupby("Experience")["Salary"].mean())

print("\nDesignation-wise Average Salary:")
print(df.groupby("Designation")["Salary"].mean())
