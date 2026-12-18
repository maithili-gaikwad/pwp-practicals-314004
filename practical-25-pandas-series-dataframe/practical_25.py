import numpy as np
import pandas as pd

arr = np.array([10, 20, 30, 40, 50])
series_from_array = pd.Series(arr, index=["a", "b", "c", "d", "e"])
print("Series from NumPy Array:\n", series_from_array)

marks_list = [85, 90, 78, 92]
series_from_list = pd.Series(marks_list, index=["Python", "Java", "DCN", "UI/UX"])
print("\nSeries from List:\n", series_from_list)

print("\nAccess element by label ('Java'):", series_from_list["Java"])
print("Access element by position (0):", series_from_list.iloc[0])

data_dict = {
    "RollNo": [101, 102, 103],
    "Name": ["Aarav", "Diya", "Rohan"],
    "Marks": [88, 94, 82]
}
df_from_dict = pd.DataFrame(data_dict)
print("\nDataFrame from Dictionary:\n", df_from_dict)

rows_list = [[201, "Sneha", 91], [202, "Pranav", 86]]
df_from_list = pd.DataFrame(rows_list, columns=["RollNo", "Name", "Marks"])
print("\nDataFrame from List:\n", df_from_list)
