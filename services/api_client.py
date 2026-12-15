import os
import requests
from dotenv import load_dotenv

load_dotenv()

BASE_URL = os.getenv(
    "BACKEND_URL",
    "http://127.0.0.1:8000"
)

def generate_questions(resume_text, settings):

    response = requests.post(
        f"{BASE_URL}/generate-questions",
        json={
            "resume_text": resume_text,
            "settings": settings
        },
        timeout=120
    )

    response.raise_for_status()

    return response.json()["questions"]

def evaluate_answers(answers, settings):

    response = requests.post(
        f"{BASE_URL}/evaluate-answers",
        json={
            "answers": answers,
            "settings": settings
        },
        timeout=180
    )

    response.raise_for_status()

    return response.json()["evaluations"]
def save_interview(settings, evaluations):

    response = requests.post(
        f"{BASE_URL}/save-interview",
        json={
            "settings": settings,
            "evaluations": evaluations
        },
        timeout=30
    )

    response.raise_for_status()

    return response.json()

def get_interview_history():

    response = requests.get(
        f"{BASE_URL}/interview-history",
        timeout=30
    )

    response.raise_for_status()

    return response.json()["history"]