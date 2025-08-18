import os
import random
import shutil
from collections import defaultdict
from sklearn.model_selection import train_test_split

# Paths
DATASET_DIR = "sorted_trees"     # your original dataset with 50 class folders
OUTPUT_DIR = "dataset" # will contain train/, test/, val/

# Split ratios
TRAIN_RATIO, TEST_RATIO, VAL_RATIO = 0.7, 0.2, 0.1

def prepare_dataset():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    for split in ["train", "test", "val"]:
        os.makedirs(os.path.join(OUTPUT_DIR, split), exist_ok=True)

    # Load all classes and images
    class_to_images = defaultdict(list)
    for class_name in os.listdir(DATASET_DIR):
        class_path = os.path.join(DATASET_DIR, class_name)
        if not os.path.isdir(class_path):
            continue
        images = [os.path.join(class_path, f) for f in os.listdir(class_path) if f.lower().endswith(".jpg")]
        class_to_images[class_name] = images

    # Find minimum class size for equalization
    min_count = min(len(imgs) for imgs in class_to_images.values())
    print(f"Equalizing classes to {min_count} images each.")

    for class_name, images in class_to_images.items():
        random.shuffle(images)
        # Equalize
        selected = images[:min_count]

        # Split into train/test/val
        train_imgs, test_imgs = train_test_split(selected, test_size=(1-TRAIN_RATIO), random_state=42)
        test_imgs, val_imgs = train_test_split(test_imgs, test_size=(VAL_RATIO/(VAL_RATIO+TEST_RATIO)), random_state=42)

        # Copy to new folders
        for split_name, split_imgs in zip(["train", "test", "val"], [train_imgs, test_imgs, val_imgs]):
            split_class_dir = os.path.join(OUTPUT_DIR, split_name, class_name)
            os.makedirs(split_class_dir, exist_ok=True)
            for img in split_imgs:
                shutil.copy(img, split_class_dir)

    print(f"Dataset prepared at: {OUTPUT_DIR}")

if __name__ == "__main__":
    prepare_dataset()
