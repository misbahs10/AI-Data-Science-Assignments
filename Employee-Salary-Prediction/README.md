
# Employee Salary Prediction

An end-to-end Machine Learning project that predicts employee salaries based on years of professional experience. It includes a trained Linear Regression model, a FastAPI backend, a Streamlit frontend, and Docker-based deployment.

## Project Overview

Employee Salary Prediction uses a Linear Regression model to estimate annual salary based on an employee's years of experience.

The project demonstrates a complete ML deployment workflow, from model training and evaluation to API development, frontend integration, and containerization.

## Features

- Salary prediction using Linear Regression
- Data analysis and model training with Jupyter Notebook
- FastAPI backend with REST API endpoints
- Interactive Streamlit frontend (SalaryIQ)
- Docker and Docker Compose deployment
- Model evaluation using multiple regression metrics
- API health-check endpoint

## Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- Matplotlib
- Seaborn
- Joblib
- FastAPI
- Streamlit
- Docker
- Docker Compose
- Jupyter Notebook

## Project Structure

```text
Employee-Salary-Prediction/
│
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── model.py
│   └── schemas.py
│
├── dataset/
│   └── Salary_Data.csv
│
├── frontend/
│   └── streamlit_app.py
│
├── models/
│   └── salary_model.pkl
│
├── notebooks/
│   └── model_training.ipynb
│
├── .dockerignore
├── .gitignore
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
└── README.md
```

## Dataset

The project uses `Salary_Data.csv`, containing 200 records with the following features:

| Column | Description |
|---|---|
| YearsExperience | Years of professional experience |
| Salary | Annual salary in USD |

**Note:** This is a synthetic educational dataset. Model performance on this dataset does not establish accuracy on real-world salary data.

## Machine Learning Model

**Algorithm:** Linear Regression

The model predicts salary using the following equation:

```text
Salary = 27741.56 + (8814.97 × YearsExperience)
```

### Model Evaluation

| Metric | Result |
|---|---:|
| Mean Absolute Error (MAE) | $5,597.94 |
| Mean Squared Error (MSE) | 53,538,979.13 |
| Root Mean Squared Error (RMSE) | $7,317.03 |
| R² Score | 0.9509 |
| 5-Fold Cross Validation Mean R² | 0.9728 |
| Cross Validation Standard Deviation | 0.0061 |

### Sample Prediction

For an employee with 5 years of experience:

```text
Predicted Annual Salary: $71,816.41
```

## Run Locally

### 1. Clone the Repository

```bash
git clone https://github.com/misbahs10/AI-Data-Science-Assignments.git
cd AI-Data-Science-Assignments/Employee-Salary-Prediction
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate it on Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Start the FastAPI Backend

```bash
uvicorn app.main:app --reload
```

API documentation:

```text
http://127.0.0.1:8000/docs
```

### 5. Start the Streamlit Frontend

Open another terminal, activate the virtual environment, and run:

```bash
streamlit run frontend/streamlit_app.py
```

Frontend:

```text
http://localhost:8501
```

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | API welcome message |
| GET | `/health` | API health check |
| POST | `/predict` | Predict employee salary |

### Example Prediction Request

**POST** `/predict`

```json
{
  "years_experience": 5
}
```

### Example Response

```json
{
  "years_experience": 5,
  "predicted_salary": 71816.41,
  "currency": "USD"
}
```

## Docker Deployment

Make sure Docker Desktop is running.

Build and start both services:

```bash
docker compose up --build -d
```

### Application URLs

| Service | URL |
|---|---|
| Streamlit Frontend | http://localhost:8502 |
| FastAPI Backend | http://localhost:8001 |
| Swagger API Docs | http://localhost:8001/docs |
| API Health Check | http://localhost:8001/health |

### Stop Containers

```bash
docker compose down
```

## Model Limitations

- The model is trained on a synthetic educational dataset.
- It uses only years of experience as its input feature.
- Predictions should not be treated as actual salary offers or market benchmarks.
- Performance on real-world salary data may differ significantly.

## Author

**Misbah Sajjad**

- GitHub: [@misbahs10](https://github.com/misbahs10)
- LinkedIn: [Misbah Sajjad](https://linkedin.com/in/misbahsajjad23)

---

*If you find this project useful, consider giving the repository a star!*
