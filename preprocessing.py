
import pandas as pd
import numpy as np

# 1. Load original dataset
df = pd.read_csv("dataset/raw_data.csv")

print("ORIGINAL DATASET:", df.shape)

# 2. Remove duplicate records
df = df.drop_duplicates()

# 3. Remove duplicate employee IDs
df = df.drop_duplicates(subset="EmployeeNumber")

# 4. Handle missing values
for col in df.columns:
    if df[col].isnull().sum() > 0:
        if df[col].dtype == "object":
            df[col] = df[col].fillna(df[col].mode()[0])
        else:
            df[col] = df[col].fillna(df[col].median())

# 5. Handle inconsistent text
for col in df.select_dtypes(include="object").columns:
    df[col] = df[col].str.strip()

# 6. Validate salary and experience
df = df[df["MonthlyIncome"] >= 0]
df = df[df["TotalWorkingYears"] >= 0]

# 7. Detect outliers using IQR
numeric_cols = ["MonthlyIncome", "TotalWorkingYears"]

for col in numeric_cols:
    Q1 = df[col].quantile(0.25)
    Q3 = df[col].quantile(0.75)
    IQR = Q3 - Q1

    lower = Q1 - 1.5 * IQR
    upper = Q3 + 1.5 * IQR

    outliers = df[(df[col] < lower) | (df[col] > upper)]

    print(f"\nOutliers in {col}: {len(outliers)}")

# 8. Save cleaned dataset
df.to_csv("dataset/cleaned_data.csv", index=False)

# 9. Encoding categorical columns
encoded_df = pd.get_dummies(
    df,
    columns=df.select_dtypes(include="object").columns,
    dtype=int
)

encoded_df.to_csv("dataset/encoded_data.csv", index=False)

# 10. Final results
print("\nDATA CLEANING COMPLETED!")
print("Final dataset shape:", df.shape)
print("Missing values:", df.isnull().sum().sum())
print("Duplicate records:", df.duplicated().sum())
print("Cleaned dataset saved successfully!")
print("Encoded dataset saved successfully!")
