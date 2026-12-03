
from fastapi import FastAPI
from app.model import predict_salary
from app.schemas import (
    SalaryPredictionRequest,
    SalaryPredictionResponse
)

app = FastAPI(
    title="Employee Salary Prediction API",
    description="Predict annual salary using Machine Learning.",
    version="1.0.0"
)


@app.get("/")
def home():
    return {
        "message": "Employee Salary Prediction API is running!"
    }


@app.get("/health")
def health():
    return {"status": "healthy"}


@app.post(
    "/predict",
    response_model=SalaryPredictionResponse
)
def predict(request: SalaryPredictionRequest):
    salary = predict_salary(request.years_experience)

    return SalaryPredictionResponse(
        years_experience=request.years_experience,
        predicted_salary=salary
    )
