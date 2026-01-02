import os
import pandas as pd

# ===============================
# FILE PATH
# ===============================
folder_path = r"C:\Users\WIN 10\OneDrive\Desktop\project 2"
file_name = "report.csv"
file_path = os.path.join(folder_path, file_name)

# ===============================
# LOAD CSV FILE
# ===============================
df = pd.read_csv(file_path)

# Clean column names (removes hidden spaces)
df.columns = df.columns.str.strip()

# ===============================
# FILTER CONDITIONS
# ===============================
filtered_df = df[
    (df["Image Quality"] == "Adequate") &
    (df["FOL findings"] == "Normal")
]

# Convert image numbers to integers & sort (skip non-numeric values)
image_numbers = sorted(
    pd.to_numeric(filtered_df["Image Number"], errors='coerce')
    .dropna()
    .astype(int)
)

# ===============================
# OUTPUT RESULT
# ===============================
print("\nImage Numbers (blank line when sequence breaks):\n")

previous = None
for num in image_numbers:
    if previous is not None and num != previous + 1:
        print()   # blank line for missing sequence
    print(num)
    previous = num
