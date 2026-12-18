
import pandas as pd

# Load the dataset
df = pd.read_csv("dataset/raw_data.csv")

# Display first 5 rows
print(df.head())

# Display dataset information
print("\nDataset Shape:")
print(df.shape)

print("\nColumn Names:")
print(df.columns.tolist())
