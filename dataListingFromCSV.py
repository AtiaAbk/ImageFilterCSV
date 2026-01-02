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

# Clean column names
df.columns = df.columns.str.strip()

# ===============================
# FILTER CONDITIONS
# ===============================
filtered_df = df[
    (df["Image Quality"] == "Adequate") &
    (df["FOL findings"] == "Normal")
]

# Convert image numbers to integers
image_numbers = sorted(
    pd.to_numeric(filtered_df["Image Number"], errors='coerce')
    .dropna()
    .astype(int)
)

# ===============================
# OUTPUT FILE PATH
# ===============================
output_file = os.path.join(folder_path, "filtered_image_numbers.txt")

# ===============================
# PRINT + SAVE OUTPUT
# ===============================
print("\nImage Numbers (blank line when sequence breaks):\n")

with open(output_file, "w") as f:
    previous = None
    for num in image_numbers:
        if previous is not None and num != previous + 1:
            print()
            f.write("\n")   # blank line in file
        print(num)
        f.write(str(num) + "\n")
        previous = num

print("\n✅ Output saved to:", output_file)
