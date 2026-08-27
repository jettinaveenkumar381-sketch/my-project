# import pandas as pd

# # Load dataset
# df = pd.read_excel("college_data.xlsx")

# # Check missing values
# print("Missing Values:")
# print(df.isnull().sum())


"""
import pandas as pd

# Load dataset
df = pd.read_excel("college_data.xlsx")

# Check missing values
print("Missing Values:")
print(df.isnull().sum())

# Find rows with missing data
missing_rows = df[df.isnull().any(axis=1)]

# Save them to a separate Excel file
missing_rows.to_excel("missing_records.xlsx", index=False)

print("\nmissing_records.xlsx created successfully")

"""

import pandas as pd

# Load dataset
df = pd.read_excel("college_data.xlsx")

# Standardize College Type
df["College type"] = df["College type"].str.title()

# Remove extra spaces from text columns
df = df.apply(lambda x: x.str.strip() if x.dtype == "object" else x)

# Remove duplicate colleges
df = df.drop_duplicates(subset=["College name"])

# Save cleaned dataset
df.to_excel("college_data_cleaned.xlsx", index=False)

print("Data Cleaning Completed Successfully!")
print("Rows:", len(df))