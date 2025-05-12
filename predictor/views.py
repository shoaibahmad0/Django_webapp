from django.shortcuts import render # type: ignore
import joblib
import numpy as np

#Loading the model
model = joblib.load("diabetes_model.pkl")


def predict_view(request):
    if request.method == 'POST':
        features = [
            float(request.POST['Pregnancies']),
            float(request.POST['Glucose']),
            float(request.POST['BloodPressure']),
            float(request.POST['SkinThickness']),
            float(request.POST['Insulin']),
            float(request.POST['BMI']),
            float(request.POST['DiabetesPedigreeFunction']),
            float(request.POST['Age'])
        ]

        prediction = model.predict([np.array(features)])

        result = "The patient likely to have Diabetes" if prediction[0] == 1 else "The patient is not likely to have Diabetes"
        return render(request, 'predictor/result.html', {'result':result})
    return render(request, 'predictor/form.html')
