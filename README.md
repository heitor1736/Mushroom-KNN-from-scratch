# Pure Python KNN Mushroom Classifier From Scratch 🍄

An end-to-end implementation of the **K-Nearest Neighbors (KNN)** machine learning algorithm built entirely in pure Python without using any external libraries (like `scikit-learn` or `numpy`). 

The project processes categorical mushroom data, applies feature normalization, calculates multi-dimensional Euclidean distances, and uses majority voting to accurately predict whether a mushroom is **edible (`e`)** or **poisonous (`p`)**.

---

## 🚀 Key Features

* **Custom Data Preprocessing:** Maps categorical string attributes into numerical representations using a specific attribute vocabulary dictionary.
* **Z-Score Feature Standardization:** Computes means ($\mu$) and standard deviations ($\sigma$) across 22 attributes without Bessel's correction, safely handling zero-variance columns.
* **Strict Test-Set Validation:** Correctly normalizes test data by reusing the exact mean and standard deviation parameters derived from the training set to prevent data leakage.
* **Multi-Dimensional Distance Matrix:** Implementation of an index-tracked Euclidean distance loop to measure similarity across a 22-dimensional space.
* **K-Nearest Tuple Sorting:** Leverages custom Python tuples `(distance, index)` to sort and isolate the $K$-nearest neighbors without losing track of their original label references.

---

## 🛠️ How it Works

The algorithm follows a strict mathematical workflow:

1. **Vocabulary Mapping:** Character data is converted to integers.
2. **Feature Scaling (Normalization):** Each attribute is scaled using:
   `X_norm = (X - mean) / std_dev`
3. **Distance Evaluation:** Calculates the Euclidean distance between each test sample and every training sample.
4. **Majority Voting:** Extracts the top $K$ closest training samples and assigns the most frequent class label ('e' or 'p') to the test sample.

---

## 💻 Tech Stack

* **Language:** Python 3.x
* **Libraries:** None (Built purely using native Python structures: lists, loops, and dicts).
