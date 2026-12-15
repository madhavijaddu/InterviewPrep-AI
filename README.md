# 🎯 InterviewPrep AI

An AI-powered interview preparation platform designed to help students and fresh graduates improve their interview skills through personalized mock interviews, automated answer evaluation, and performance tracking.

## Project Demonstration

[Watch Complete Demonstration Video](https://drive.google.com/file/d/1KPRUJZWqUE4ZVvW2xD1cNQNFfNTod68H/view?usp=drive_link)

## Features

- Resume-based interview question generation
- Role-specific mock interviews
- Customizable interview type and difficulty
- AI-powered answer evaluation
- Individual scores and constructive feedback
- Improved sample answers
- Question-wise performance visualization
- Skill gap analysis
- Personalized learning recommendations
- Interview history and performance tracking

## Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python |
| Frontend | Streamlit |
| Backend | FastAPI |
| Database | MySQL |
| AI Integration | Google Gemini API |
| PDF Processing | PyMuPDF |
| API Communication | REST APIs, Requests, JSON |
| Data Validation | Pydantic |
| Version Control | Git and GitHub |

## System Architecture

```mermaid
flowchart TD
    A[User] --> B[Streamlit Frontend]
    B <-->|REST API| C[FastAPI Backend]
    C <--> D[Gemini API]
    C <--> E[MySQL Database]
```

## Application Workflow

1. Upload an anonymized PDF resume.
2. Select the target job role, interview type, and difficulty.
3. Generate personalized interview questions.
4. Complete the mock interview.
5. Receive AI-generated scores and feedback.
6. Review skill gaps and learning recommendations.
7. Save interview results.
8. Track previous interview performance.

## Application Screenshots

### Homepage

![Homepage](screenshots/homepage.png)

### Results Dashboard

![Results Dashboard](screenshots/results_dashboard.png)

### Interview History

![Interview History](screenshots/interview_history.png)

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | / | Welcome message |
| GET | /health | Backend health check |
| POST | /generate-questions | Generate interview questions |
| POST | /evaluate-answers | Evaluate candidate answers |
| POST | /save-interview | Save interview results |
| GET | /interview-history | Retrieve interview history |

## Installation and Setup

### Prerequisites

- Python
- MySQL Server
- Git
- Gemini API key

### 1. Clone the repository

```bash
git clone https://github.com/madhavijaddu/InterviewPrep-AI.git
cd InterviewPrep-AI
```

### 2. Create a virtual environment

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file using `.env.example` as a reference.

Enter your Gemini API key, model name, and MySQL credentials.

### 5. Configure the database

Start MySQL Server and execute the SQL commands in `database.sql` using MySQL Workbench.

### 6. Run the backend

```bash
uvicorn backend.main:app --reload
```

Backend: http://127.0.0.1:8000

API Documentation: http://127.0.0.1:8000/docs

### 7. Run the frontend

Open another terminal and activate the virtual environment.

```bash
streamlit run app.py
```

Application: http://localhost:8501

## Limitations

- AI-generated scores and feedback are approximate.
- Resume extraction supports text-based PDFs.
- Gemini API usage is subject to quota limits.
- User authentication is not implemented.
- Interview history is shared within the application.
- The application is intended for local, single-user demonstration.
- Users should avoid submitting confidential information.

## Future Enhancements

- User authentication and authorization
- Individual user dashboards
- Voice-based mock interviews
- Improved resume processing
- Secure cloud deployment

## Developer

**Madhavi Jaddu**

B.Tech CSE(Cyber Security)

- GitHub: https://github.com/madhavijaddu
- LinkedIn: https://www.linkedin.com/in/madhavi-jaddu-5a3a1a2a6