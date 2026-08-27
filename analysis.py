# import pandas as pd

# df = pd.read_excel("college_data.xlsx")

# print("Rows:", len(df))
# print("Columns:", len(df.columns))

# print("\nColumns:")
# print(df.columns.tolist())
# import pandas as pd

# # Load dataset
# df = pd.read_excel("college_data.xlsx")

# print("Total Colleges:", len(df))

# print("\nColleges by State:")
# print(df["State"].value_counts())

# print("\nColleges by Type:")
# print(df["College type"].value_counts())

# print("\nNAAC Grades:")
# print(df["NAAC grade"].value_counts())

"""
import pandas as pd

df = pd.read_excel("college_data.xlsx")

# Standardize college type
df["College type"] = df["College type"].str.title()

print(df["College type"].value_counts())

"""

import pandas as pd

# Load cleaned dataset
df = pd.read_excel("college_data_cleaned.xlsx")

print("===== STUDENT STRENGTH ANALYSIS =====")

print("\nAverage Student Strength:")
print(round(df["Student strength"].mean(), 2))

print("\nHighest Student Strength:")
print(df["Student strength"].max())

print("\nLowest Student Strength:")
print(df["Student strength"].min())

print("\nTop 10 Colleges by Student Strength:")
top10 = df.sort_values(by="Student strength", ascending=False)

print(top10[["College name", "Student strength"]].head(10))