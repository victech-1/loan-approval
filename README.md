# Loan Approval Prediction System

## 📌 Project Overview

This project is an end-to-end **Machine Learning Loan Approval Prediction System** that predicts whether a loan applicant is eligible for a loan based on financial and personal information.

The project goes beyond model training by integrating:

* Proper data preprocessing using pipelines
* Robust model evaluation and validation
* Hyperparameter tuning
* A simple user interface for real-world interaction

It demonstrates how machine learning models are applied in **real business decision-making**, particularly in the banking and finance sector.

---

## 🎯 Business Objective

The goal is to assist financial institutions in making **data-driven loan approval decisions** by:

* Reducing the risk of approving high-risk borrowers
* Improving consistency in loan decisions
* Supporting human decision-makers with predictive insights

The problem is framed as a **binary classification task**:

* **1** → Loan Approved
* **0** → Loan Rejected

---

## 🧠 Machine Learning Approach

### Type of Learning

* **Supervised Learning**
* **Binary Classification**

### Algorithms Used

The following models were explored and compared:

* Logistic Regression (baseline, interpretable)
* Decision Tree Classifier
* Random Forest Classifier
* Ensemble methods (e.g., Voting Classifier)

The final model was selected based on **cross-validated performance** and business-aligned metrics.

---

## 📊 Evaluation Strategy

To ensure reliable and unbiased performance:

* **Stratified K-Fold Cross-Validation** was used to preserve class distribution
* **Confusion Matrix** to analyze types of errors
* **Classification Report** to examine precision, recall, and F1-score
* **ROC AUC** to measure overall class separation ability

### Why Accuracy Was Not Used Alone

Accuracy can be misleading in imbalanced datasets such as loan approvals. Instead, priority was given to:

* **Precision** (to avoid approving risky borrowers)
* **ROC AUC** (for generalization performance)

---

## ⚙️ Data Preprocessing

All preprocessing was handled using a **Scikit-learn Pipeline** to prevent data leakage and ensure consistency.

### Preprocessing Steps

* Handling missing values
* Scaling numerical features
* One-Hot Encoding categorical variables

This allows raw user input to be passed directly to the model without manual preprocessing.

---

## 🔧 Hyperparameter Tuning

* **RandomizedSearchCV** was used for efficient hyperparameter optimization
* Tuning was performed using cross-validation
* Optimization metric: **ROC AUC**

This approach balances model performance and computational efficiency.

---

## 🧪 Project Workflow

1. Data loading and inspection
2. Exploratory Data Analysis (EDA)
3. Feature-to-business logic mapping
4. Preprocessing pipeline creation
5. Model training and comparison
6. Cross-validation and evaluation
7. Hyperparameter tuning
8. Model selection
9. Model persistence using `joblib`
10. UI and prediction integration

---

## 💾 Model Saving

The final trained pipeline (including preprocessing and model) is saved using **joblib**:

```
best_model.joblib
```

Saving the full pipeline ensures consistent preprocessing during inference.

---

## 🖥 User Interface

A simple user interface allows users to:

* Enter loan application details
* Submit the application
* Receive an instant prediction (Approved / Rejected)

The UI communicates with the trained model via a Python backend.

---

## 🛠 Technologies Used

* Python
* pandas, NumPy
* scikit-learn
* joblib
* Flask (for UI integration)
* HTML/CSS (basic frontend)

---


---

## 🚀 How to Run the Project

1. Clone the repository
2. Create and activate a virtual environment
3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```
4. Run the application:

   ```bash
   python app.py
   ```
5. Open the browser and interact with the loan application form
