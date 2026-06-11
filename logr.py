import pandas as pd
from sklearn.linear_model import LogisticRegression
import matplotlib.pyplot as plt

#loading the dataset
df=pd.read_csv("diabetes.csv")
#print(df.head())

#features and target variable
X=df.drop("Outcome",axis=1)
y=df["Outcome"]

#creating the model
model=LogisticRegression(max_iter=0)
model.fit(X,y)

#values of the parameters
print("Intercept:",model.intercept_[0])
print("Coefficients:")
for feature,coef in zip(X.columns,model.coef_[0]):
    print(feature,":",coef)

#prediction time
patient = pd.DataFrame({
    "Pregnancies": [2],
    "Glucose": [120],
    "BloodPressure": [70],
    "SkinThickness": [20],
    "Insulin": [80],
    "BMI": [25.0],
    "DiabetesPedigreeFunction": [0.5],
    "Age": [30]
})

prediction=model.predict(patient)
print("Predicted Outcome:",prediction[0])

predicted_probability=model.predict_proba(patient)
print("Predicted Probability of Not Having Diabetes:",predicted_probability[0][0]*100)
print("Predicted Probability of Having Diabetes:",predicted_probability[0][1]*100)

