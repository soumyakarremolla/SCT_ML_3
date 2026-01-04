"""
Train and evaluate an SVM classifier for the Dogs vs. Cats dataset.

- Loads X_train, X_test, y_train, y_test from .npy files
- Trains an SVM (scikit-learn)
- Evaluates accuracy and prints a classification report

Usage:
    python train_and_evaluate_svm.py

Requirements:
    - scikit-learn, numpy
"""

import numpy as np
from sklearn.svm import SVC
from sklearn.metrics import accuracy_score, classification_report

def main():
    X_train = np.load("X_train.npy")
    X_test = np.load("X_test.npy")
    y_train = np.load("y_train.npy")
    y_test = np.load("y_test.npy")

    print("Training SVM classifier...")
    clf = SVC(kernel="linear", random_state=42)
    clf.fit(X_train, y_train)

    print("Evaluating on test set...")
    y_pred = clf.predict(X_test)
    acc = accuracy_score(y_test, y_pred)
    print(f"Test Accuracy: {acc:.4f}")
    print("Classification Report:")
    print(classification_report(y_test, y_pred, target_names=["Cat", "Dog"]))

if __name__ == "__main__":
    main()
