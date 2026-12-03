
from pydantic import BaseModel, Field


class SalaryPredictionRequest(BaseModel):
    years_experience: float = Field(
        ...,
        ge=0,
        le=50,
        description="Years of professional experience"
    )


class SalaryPredictionResponse(BaseModel):
    years_experience: float
    predicted_salary: float
    currency: str = "USD"
