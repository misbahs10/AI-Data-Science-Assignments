
import joblib
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
MODEL_PATH = BASE_DIR / "models" / "salary_model.pkl"

model = joblib.load(MODEL_PATH)


def predict_salary(years_experience: float) -> float:
    prediction = model.predict([[years_experience]])
    return round(float(prediction[0]), 2)
