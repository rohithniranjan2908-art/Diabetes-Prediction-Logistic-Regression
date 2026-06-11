# Diabetes Prediction using Logistic Regression

## Project Overview

This project predicts whether a patient is likely to have diabetes using Logistic Regression.

The model is trained on the Pima Indians Diabetes Dataset and uses several medical features such as glucose level, BMI, blood pressure, age, and insulin level to make predictions.

---

## Dataset Features

* Pregnancies
* Glucose
* BloodPressure
* SkinThickness
* Insulin
* BMI
* DiabetesPedigreeFunction
* Age

### Target Variable

* Outcome = 1 → Diabetes
* Outcome = 0 → No Diabetes

---

## Technologies Used

* Python
* Pandas
* Scikit-learn

---

## Project Workflow

1. Load and explore the dataset
2. Perform data visualization
3. Train a Logistic Regression model
4. Analyze model coefficients
5. Predict diabetes status for new patients
6. Calculate model accuracy

---

## Visualizations

The project includes:

* Diabetes class distribution
* Correlation heatmap
* Glucose vs BMI scatter plot
* Logistic Regression coefficient analysis

---

## Installation

Clone the repository:

```bash
git clone <repository-url>
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the project:

```bash
python diabetes_prediction.py
```

---

## Example Prediction

Input:

* Pregnancies: 2
* Glucose: 120
* BloodPressure: 70
* SkinThickness: 20
* Insulin: 80
* BMI: 25.0
* DiabetesPedigreeFunction: 0.5
* Age: 30

Output:

No Diabetes

## Machine Learning Concepts Used

* Logistic Regression
* Sigmoid Function
* Probability Prediction
* Binary Classification

---

## Future Improvements

* Train/Test Split
* Feature Scaling
* Confusion Matrix
* Precision and Recall
* Cross Validation
* Hyperparameter Tuning

---
