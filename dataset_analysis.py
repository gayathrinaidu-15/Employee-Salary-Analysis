
import pandas as pd

# Load dataset
df = pd.read_csv("dataset/raw_data.csv")

# 1. Dataset shape
print("DATASET SHAPE")
print(df.shape)

# 2. First 5 records
print("\nFIRST 5 RECORDS")
print(df.head())

# 3. Dataset information
print("\nDATASET INFORMATION")
df.info()

# 4. Missing values
print("\nMISSING VALUES")
print(df.isnull().sum())

# 5. Duplicate records
print("\nDUPLICATE RECORDS")
print(df.duplicated().sum())

# 6. Statistical information
print("\nSTATISTICAL SUMMARY")
print(df.describe())


print("\nMISSING VALUES IN DATASET")
print(df.isnull().sum().sum())

print("\nCOLUMNS WITH MISSING VALUES")
print(df.isnull().sum()[df.isnull().sum() > 0])

print("\nDUPLICATE RECORDS")
print(df.duplicated().sum())

print("\nUNIQUE EMPLOYEE IDs")
print(df["EmployeeNumber"].nunique())
