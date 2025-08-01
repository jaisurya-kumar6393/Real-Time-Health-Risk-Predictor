# predictor/forms.py

from django import forms

class HeartForm(forms.Form):
    age = forms.IntegerField(label="Age")
    sex = forms.ChoiceField(label="Sex", choices=[(1, "Male"), (0, "Female")])
    cp = forms.ChoiceField(label="Chest Pain Type", choices=[(0, "Typical Angina"), (1, "Atypical Angina"), (2, "Non-anginal Pain"), (3, "Asymptomatic")])
    trestbps = forms.IntegerField(label="Resting Blood Pressure")
    chol = forms.IntegerField(label="Cholesterol")
    fbs = forms.ChoiceField(label="Fasting Blood Sugar > 120 mg/dl", choices=[(1, "True"), (0, "False")])
    restecg = forms.ChoiceField(label="Resting ECG", choices=[(0, "Normal"), (1, "ST-T wave abnormality"), (2, "Left ventricular hypertrophy")])
    thalach = forms.IntegerField(label="Max Heart Rate Achieved")
    exang = forms.ChoiceField(label="Exercise Induced Angina", choices=[(1, "Yes"), (0, "No")])
    oldpeak = forms.FloatField(label="ST Depression")
    slope = forms.ChoiceField(label="Slope of Peak Exercise ST Segment", choices=[(0, "Upsloping"), (1, "Flat"), (2, "Downsloping")])
    ca = forms.ChoiceField(label="Number of Major Vessels Colored", choices=[(0, "0"), (1, "1"), (2, "2"), (3, "3")])
    thal = forms.ChoiceField(label="Thalassemia", choices=[(0, "Normal"), (1, "Fixed Defect"), (2, "Reversible Defect")])
