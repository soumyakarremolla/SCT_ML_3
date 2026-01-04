"""
Preprocess images from the Dogs vs. Cats dataset for SVM classification.

- Resizes images to 64x64
- Converts to grayscale
- Flattens to 1D feature vectors
- Saves features and labels as .npy files

Usage:
    python preprocess_images.py

Requirements:
    - Dataset extracted to data/train/
    - Packages: numpy, opencv-python, tqdm
"""

import os
import cv2
import numpy as np
from tqdm import tqdm

IMAGE_SIZE = 64  # Resize images to 64x64
DATA_DIR = "data/train"
OUTPUT_FEATURES = "features.npy"
OUTPUT_LABELS = "labels.npy"
MAX_IMAGES_PER_CLASS = 2000  # Limit for speed/memory; adjust as needed

def get_label(filename):
    # Filenames are like 'cat.0.jpg' or 'dog.1234.jpg'
    return 0 if filename.startswith("cat") else 1

def main():
    features = []
    labels = []
    cat_count = 0
    dog_count = 0

    for fname in tqdm(os.listdir(DATA_DIR)):
        if not (fname.endswith(".jpg") or fname.endswith(".jpeg") or fname.endswith(".png")):
            continue
        label = get_label(fname)
        if label == 0 and cat_count >= MAX_IMAGES_PER_CLASS:
            continue
        if label == 1 and dog_count >= MAX_IMAGES_PER_CLASS:
            continue

        img_path = os.path.join(DATA_DIR, fname)
        img = cv2.imread(img_path, cv2.IMREAD_GRAYSCALE)
        if img is None:
            continue
        img = cv2.resize(img, (IMAGE_SIZE, IMAGE_SIZE))
        features.append(img.flatten())
        labels.append(label)
        if label == 0:
            cat_count += 1
        else:
            dog_count += 1

    features = np.array(features)
    labels = np.array(labels)
    np.save(OUTPUT_FEATURES, features)
    np.save(OUTPUT_LABELS, labels)
    print(f"Saved {features.shape[0]} samples to {OUTPUT_FEATURES} and {OUTPUT_LABELS}")

if __name__ == "__main__":
    main()
