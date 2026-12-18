import os
import pandas as pd

csv_path = os.path.join(os.path.dirname(__file__), "students.csv")
df = pd.read_csv(csv_path)

print("Loaded CSV DataFrame:\n", df)
print("\nFirst 3 Rows:\n", df.head(3))
print("\nSummary Statistics:\n", df.describe())
print("\nStudents with Marks >= 85:\n", df[df["Marks"] >= 85])
print("\nAverage Marks by Branch:\n", df.groupby("Branch")["Marks"].mean())
