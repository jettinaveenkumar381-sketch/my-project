#   chart1 for number of colleges state wise
"""
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_excel("college_data.xlsx")

# Fix Private/private issue
df["College type"] = df["College type"].str.title()

state_counts = df["State"].value_counts()

state_counts.plot(kind="bar")

plt.title("Number of Colleges by State")
plt.xlabel("State")
plt.ylabel("Number of Colleges")

plt.tight_layout()
plt.show()
"""

# chart 2 for college types

"""
import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_excel("college_data.xlsx")

# Standardize values
df["College type"] = df["College type"].str.title()

# Count college types
type_counts = df["College type"].value_counts()

# Create chart
type_counts.plot(kind="bar")

plt.title("Colleges by Type")
plt.xlabel("College Type")
plt.ylabel("Number of Colleges")

plt.tight_layout()
plt.show()


"""


# chart3 NAAC grade chart
"""
import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_excel("college_data.xlsx")

# Count NAAC grades
naac_counts = df["NAAC grade"].value_counts()

# Create chart
naac_counts.plot(kind="bar")

plt.title("Distribution of NAAC Grades")
plt.xlabel("NAAC Grade")
plt.ylabel("Number of Colleges")

plt.tight_layout()
plt.show()
"""

# chart 4 top 10 colleges by student strength


import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_excel("college_data.xlsx")

# Remove rows where Student strength is missing
df = df.dropna(subset=["Student strength"])

# Get top 10 colleges
top10 = df.sort_values(by="Student strength", ascending=False).head(10)

# Create chart
plt.figure(figsize=(12,6))
plt.bar(top10["College name"], top10["Student strength"])

plt.title("Top 10 Colleges by Student Strength")
plt.xlabel("College Name")
plt.ylabel("Student Strength")

plt.xticks(rotation=90)

plt.tight_layout()
plt.show()



