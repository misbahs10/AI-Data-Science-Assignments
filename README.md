# AI & Data Science Assignments

A growing collection of practical projects, assignments, and experiments in **Artificial Intelligence, Data Science, Machine Learning, Generative AI, Agentic AI, and Automation**.

This repository showcases my continuous learning journey through hands-on development, practical problem-solving, and building real-world applications using modern technologies.

## About This Repository

The purpose of this repository is to turn theoretical knowledge into practical solutions by developing projects across different areas of AI and Data Science.

It is an evolving portfolio. New projects and assignments will be added as I continue learning, experimenting, and exploring emerging technologies.

## Project Directory

Projects are organized by their primary domain. Each project has its own folder containing its source code, dependencies, and individual documentation.

### Artificial Intelligence & AI Agents

| Project | Description | Technologies |
|---|---|---|
| [AI Task Agent](./ai_task_agent/) | AI-powered task management assistant with integrated tools. | Python, Groq, Streamlit |
| [Memory-Enabled AI Agent](./memory-enabled-agent/) | Conversational AI agent with persistent memory and semantic retrieval. | Python, Groq, SQLite, FastEmbed |

### Computer Vision & Document Intelligence

| Project | Description | Technologies |
|---|---|---|
| [VisionText – AI OCR Studio](./OCR-FastAPI-Assignment/) | Extracts editable text from document images using AI-powered OCR. | Python, FastAPI, Streamlit, Groq Vision AI, Docker |

### Data Science & Machine Learning

| Project | Description | Technologies |
|---|---|---|
| [Employee Salary Prediction](./Employee-Salary-Prediction/) | Predicts employee salaries based on years of experience using a trained Linear Regression model. Includes model evaluation, a FastAPI backend, Streamlit frontend, and Docker deployment. | Python, Pandas, NumPy, Scikit-learn, FastAPI, Streamlit, Docker |

### Generative AI & LLM Applications

*More projects in this category will be added as they are developed.*

### Agentic AI & Workflow Automation

*More projects in this category will be added as they are developed.*

---

## Technologies & Tools

Technologies used across different projects include:

- **Programming:** Python, SQL
- **AI & LLMs:** Groq API, Generative AI, LLMs, AI Agents
- **Machine Learning:** Scikit-learn, Linear Regression
- **Data Analysis:** Pandas, NumPy
- **Backend Development:** FastAPI
- **Frontend Development:** Streamlit
- **Databases:** SQLite
- **Semantic Search:** FastEmbed
- **Image Processing:** Pillow
- **Automation & Deployment:** Docker, Docker Compose
- **Version Control:** Git, GitHub

*The technology stack may vary from project to project.*

## Repository Structure

```text
AI-Data-Science-Assignments/
│
├── ai_task_agent/
│
├── memory-enabled-agent/
│
├── OCR-FastAPI-Assignment/
│
├── Employee-Salary-Prediction/
│   ├── app/
│   ├── dataset/
│   ├── frontend/
│   ├── models/
│   ├── notebooks/
│   ├── .dockerignore
│   ├── .gitignore
│   ├── Dockerfile
│   ├── docker-compose.yml
│   ├── requirements.txt
│   └── README.md
│
├── .gitignore
└── README.md
```

This structure will grow as new projects and assignments are added.

## Getting Started

Clone the repository:

```bash
git clone https://github.com/misbahs10/AI-Data-Science-Assignments.git
```

Navigate to the repository:

```bash
cd AI-Data-Science-Assignments
```

Explore the project folders and follow the individual README instructions to install dependencies and run each application.

## Adding New Projects

New projects will be organized according to their primary domain.

To add a project:

1. Create a new project folder in the repository.
2. Add the source code, required files, and dependencies.
3. Create a project-specific `README.md` with setup and usage instructions.
4. Add the project to the relevant category in the root Project Directory.
5. Update the Repository Structure section.
6. Update the Technologies & Tools section if a new technology is introduced.

## Security

- API keys and credentials should be stored in environment variables.
- `.env` files must not be committed to GitHub.
- Use `.env.example` to document required environment variables without exposing secrets.
- Virtual environments, cache files, and unnecessary generated files should be excluded from version control.

## Author

**Misbah Sajjad**

Aspiring AI Engineer | Artificial Intelligence & Data Science

- GitHub: [@misbahs10](https://github.com/misbahs10)
- LinkedIn: [Misbah Sajjad](https://linkedin.com/in/misbahsajjad23)

---

*Learning by building. Exploring AI. Creating practical solutions.*
