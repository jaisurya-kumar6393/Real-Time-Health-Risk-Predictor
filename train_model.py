# train_model.py

from pathlib import Path

import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
import joblib

BASE_DIR = Path(__file__).resolve().parent

# Step 1: Load the dataset
df = pd.read_csv(BASE_DIR / "dataset" / "heart.csv")

# Step 2: Features and Target
X = df.drop("target", axis=1)
y = df["target"]

# Step 3: Train-test split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Step 4: Train model
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# Step 5: Save trained model
model_path = BASE_DIR / "predictor" / "heart_disease_model.pkl"
joblib.dump(model, model_path)

print(f"✅ Model training done and saved at: {model_path}")
