import os
import pandas as pd

# -------------------- FILE PATH --------------------
folder_path = r"C:\Users\WIN 10\OneDrive\Desktop\project 2"
file_name = "report.csv"
file_path = os.path.join(folder_path, file_name)

# -------------------- READ CSV SAFELY --------------------
df = pd.read_csv(
    file_path,
    low_memory=False,      # VERY IMPORTANT - reads all at once
    encoding="utf-8"
)

print(f"[*] Total rows in CSV: {len(df)}")
print(f"[*] Columns: {list(df.columns)}\n")

# -------------------- CLEAN COLUMN NAMES --------------------
df.columns = df.columns.str.strip()

# -------------------- CLEAN IMAGE QUALITY COLUMN --------------------
df["Image Quality"] = df["Image Quality"].str.strip()

# -------------------- CLEAN FOL FINDINGS COLUMN --------------------
df["FOL findings"] = df["FOL findings"].str.strip()

# -------------------- CLEAN IMAGE NUMBER COLUMN --------------------
# Convert everything to string first
df["Image Number"] = df["Image Number"].astype(str)

# Remove unwanted characters (spaces, commas, etc.)
df["Image Number"] = df["Image Number"].str.strip()
df["Image Number"] = df["Image Number"].str.replace(r"[^\d]", "", regex=True)

# Convert to numeric
df["Image Number"] = pd.to_numeric(df["Image Number"], errors="coerce")

# -------------------- DEBUG: CHECK FILTER CONDITIONS --------------------
print("[*] DIAGNOSTIC INFO:")
print(f"    - Rows with 'Adequate' quality: {(df['Image Quality'] == 'Adequate').sum()}")
print(f"    - Rows with 'Normal' findings: {(df['FOL findings'] == 'Normal').sum()}")

# -------------------- FILTER CONDITIONS --------------------
filtered_df = df[
    (df["Image Quality"] == "Adequate") &
    (df["FOL findings"] == "Normal")
]

print(f"    - Rows matching BOTH criteria: {len(filtered_df)}\n")

# -------------------- SORT IMAGE NUMBERS --------------------
image_numbers = (
    filtered_df["Image Number"]
    .dropna()
    .astype(int)
    .sort_values()
    .tolist()
)

# -------------------- DEBUG CHECK --------------------
print("[+] RESULTS:")
if image_numbers:
    print(f"    - Min image number: {min(image_numbers)}")
    print(f"    - Max image number: {max(image_numbers)}")
    print(f"    - Total images found: {len(image_numbers)}")
else:
    print("    [!] WARNING: No images found matching criteria!")

# -------------------- OUTPUT FILE --------------------
output_file = os.path.join(folder_path, "filtered_image_numbers.txt")

print(f"\n[*] Writing results to: {output_file}\n")
print("Image Numbers (blank line when sequence breaks):\n")

with open(output_file, "w") as f:
    previous = None
    for num in image_numbers:
        if previous is not None and num != previous + 1:
            print()
            f.write("\n")
        print(num)
        f.write(f"{num}\n")
        previous = num

print(f"\n[+] Output saved to: {output_file}")
