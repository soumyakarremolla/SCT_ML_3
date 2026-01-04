"""
Script to download and extract the Kaggle 'Dogs vs. Cats' dataset.

Instructions:
1. Place your Kaggle API token (kaggle.json) in ~/.kaggle/ or in the current directory.
   - You can download your API token from https://www.kaggle.com/<username>/account
2. Install the Kaggle API if not already installed:
   pip install kaggle
3. Run this script:
   python download_dataset.py

The dataset will be downloaded and extracted to the 'data' directory.
"""

import os
import zipfile
import subprocess

KAGGLE_DATASET = "dogs-vs-cats"
KAGGLE_COMPETITION = "dogs-vs-cats"
DATA_DIR = "data"
ZIP_FILE = "dogs-vs-cats.zip"

def download_dataset():
    if not os.path.exists(DATA_DIR):
        os.makedirs(DATA_DIR)
    # Download using Kaggle API
    print("Downloading dataset from Kaggle...")
    result = subprocess.run([
        "kaggle", "competitions", "download", "-c", KAGGLE_COMPETITION, "-p", DATA_DIR
    ])
    if result.returncode != 0:
        print("Failed to download dataset. Make sure Kaggle API is installed and kaggle.json is configured.")
        exit(1)
    print("Download complete.")

def extract_zip():
    zip_path = os.path.join(DATA_DIR, "dogs-vs-cats.zip")
    if not os.path.exists(zip_path):
        print(f"Zip file not found: {zip_path}")
        exit(1)
    print("Extracting zip file...")
    with zipfile.ZipFile(zip_path, "r") as zip_ref:
        zip_ref.extractall(DATA_DIR)
    print("Extraction complete.")

if __name__ == "__main__":
    download_dataset()
    extract_zip()
