import pandas as pd 
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score

import joblib

#loading our dataset
url = url = "https://raw.githubusercontent.com/jbrownlee/Datasets/master/pima-indians-diabetes.data.csv"
columns = ['Pregnancies', 'Glucose', 'BloodPressure', 'SkinThickness', 'Insulin', 
           'BMI', 'DiabetesPedigreeFunction', 'Age', 'Outcome']
dataframe = pd.read_csv(url, names=columns)


#split our features and target

x = dataframe.drop("Outcome", axis=1)
y = dataframe["Outcome"]


# Divide dataset into training and testing parts

x_train, x_test, y_train, y_test = train_test_split(x,y, test_size=0.2, random_state=42)

#moldel selection

model = LogisticRegression(max_iter=1000)
model.fit(x_train,y_train)

#model evaluation
y_pred = model.predict(x_test)
accuracy = accuracy_score(y_test, y_pred)
print(f"Accuracy: {accuracy:.2f}")

#saving the model
joblib.dump(model, "diabetes_model.pkl")
print("model save as diabetes_model.pkl")

