from pathlib import Path

from django.shortcuts import render
import joblib
import pandas as pd

MODEL_PATH = Path(__file__).resolve().parent / "heart_disease_model.pkl"
model = joblib.load(MODEL_PATH)

def home(request):
    return render(request, 'index.html')

def predict_heart_disease(request):
    if request.method == 'POST':
        try:
            data = {
                'age': int(request.POST['age']),
                'sex': int(request.POST['sex']),
                'cp': int(request.POST['cp']),
                'trestbps': int(request.POST['trestbps']),
                'chol': int(request.POST['chol']),
                'fbs': int(request.POST['fbs']),
                'restecg': int(request.POST['restecg']),
                'thalach': int(request.POST['thalach']),
                'exang': int(request.POST['exang']),
                'oldpeak': float(request.POST['oldpeak']),
                'slope': int(request.POST['slope']),
                'ca': int(request.POST['ca']),
                'thal': int(request.POST['thal'])
            }

            input_df = pd.DataFrame([data])
            prediction = model.predict(input_df)[0]

            result = "Positive - High Risk of Heart Disease ⚠️" if prediction == 1 else "Negative - Low Risk 😊"
            return render(request, 'predictor/result.html', {'result': result})

        except Exception as e:
            return render(request, 'predictor/predict.html', {'error': str(e)})

    return render(request, 'predictor/predict.html')
# predictor/views.py

def about(request):
    return render(request, 'predictor/about.html')

