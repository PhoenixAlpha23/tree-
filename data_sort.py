import os
import shutil
import pandas as pd

# === Paths ===
base_dir = "downloaded_images"       # your current dataset
excel_file = "sort_tree.xlsx"      # update with your Excel filename
output_dir = "sorted_trees"           # new folder for sorted dataset

# === Load Excel ===
df = pd.read_excel(excel_file)
print("Excel loaded. First few rows:")
print(df.head())

# Convert IDs to string to match folder names
id_to_label = dict(zip(df["tree_details_id"].astype(str), df["tree_name"]))

# === Create output directory ===
os.makedirs(output_dir, exist_ok=True)

# === Map and copy images ===
image_label_map = []
for dir_id in os.listdir(base_dir):
    dir_path = os.path.join(base_dir, dir_id)
    if not os.path.isdir(dir_path):
        continue

    if dir_id in id_to_label:
        label = id_to_label[dir_id]
        label_dir = os.path.join(output_dir, label)
        os.makedirs(label_dir, exist_ok=True)

        for img in os.listdir(dir_path):
            src_path = os.path.join(dir_path, img)
            dst_path = os.path.join(label_dir, f"{dir_id}_{img}")
            shutil.copy2(src_path, dst_path)  # copy file
            image_label_map.append((src_path, label, dst_path))
    else:
        print(f"⚠️ No label found for directory: {dir_id}")

# === Summary ===
print("\n✅ Sorting complete!")
print(f"Images saved inside '{output_dir}/' by tree_name.\n")

# Print first 10 mappings
for src, label, dst in image_label_map[:10]:
    print(f"{src} → {label} → {dst}")
