# SVM Cats vs. Dogs Classifier

This project implements a Support Vector Machine (SVM) to classify images of cats and dogs using the Kaggle "Dogs vs. Cats" dataset.

## Project Structure

- `download_dataset.py` — Download and extract the dataset from Kaggle
- `preprocess_images.py` — Preprocess images (resize, grayscale, flatten)
- `split_data.py` — Split data into training and testing sets
- `train_and_evaluate_svm.py` — Train and evaluate the SVM classifier
- `requirements.txt` — Python dependencies

## Setup Instructions

1. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Kaggle API setup:**
   - Create a Kaggle account and download your API token (`kaggle.json`) from https://www.kaggle.com/<username>/account
   - Place `kaggle.json` in `~/.kaggle/` or the current directory.

3. **Download and extract the dataset:**
   ```bash
   python download_dataset.py
   ```
   - The images will be extracted to `data/train/`.

4. **Preprocess images:**
   ```bash
   python preprocess_images.py
   ```
   - This will create `features.npy` and `labels.npy`.

5. **Split data into train/test sets:**
   ```bash
   python split_data.py
   ```
   - This will create `X_train.npy`, `X_test.npy`, `y_train.npy`, `y_test.npy`.

6. **Train and evaluate the SVM:**
   ```bash
   python train_and_evaluate_svm.py
   ```
   - Prints test accuracy and a classification report.

## Notes

- The preprocessing script limits to 2000 images per class for speed/memory. Adjust `MAX_IMAGES_PER_CLASS` in `preprocess_images.py` as needed.
- All scripts assume the working directory is `svm_cats_vs_dogs/`.
- The SVM uses a linear kernel for simplicity. You can experiment with other kernels or feature extraction methods for improved performance.

## Requirements

See `requirements.txt` for all dependencies.

## License

MIT License
