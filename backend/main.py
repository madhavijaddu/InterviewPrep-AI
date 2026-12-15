import json
import mysql.connector

from backend.database import get_connection
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from typing import Literal

from services.ai_service import (
    generate_questions,
    evaluate_answers
)


app = FastAPI(
    title="InterviewPrep AI API",
    description="Backend API for AI interview preparation",
    version="1.0.0"
)


# Request models

class InterviewSettings(BaseModel):

    job_role: str

    interview_type: Literal["Technical", "HR", "Mixed"]

    difficulty: Literal[
        "Beginner", "Intermediate", "Advanced"
    ]

    question_count: Literal[5, 10, 15]


class QuestionRequest(BaseModel):

    resume_text: str = Field(min_length=1)

    settings: InterviewSettings


class InterviewAnswer(BaseModel):

    question: str

    answer: str

    status: Literal["Answered", "Skipped"]


class EvaluationRequest(BaseModel):

    answers: list[InterviewAnswer] = Field(
        min_length=1,
        max_length=15
    )

    settings: InterviewSettings

class HistoryRequest(BaseModel):

    settings: InterviewSettings

    evaluations: list[dict] = Field(
        min_length=1,
        max_length=15
    )
# Home API

@app.get("/")
def home():

    return {
        "message": "Welcome to InterviewPrep AI API"
    }


# Health check API

@app.get("/health")
def health():

    return {
        "status": "healthy"
    }


# Generate interview questions API

@app.post("/generate-questions")
def generate_questions_api(data: QuestionRequest):

    try:

        questions = generate_questions(
            data.resume_text,
            data.settings.model_dump()
        )

        return {
            "questions": questions
        }

    except Exception as e:

        raise HTTPException(
            status_code=502,
            detail="Unable to generate interview questions."
        ) from e


# Evaluate interview answers API

@app.post("/evaluate-answers")
def evaluate_answers_api(data: EvaluationRequest):

    if len(data.answers) != data.settings.question_count:

        raise HTTPException(
            status_code=400,
            detail="Interview answer count does not match."
        )

    try:

        answers = [
            item.model_dump()
            for item in data.answers
        ]

        evaluations = evaluate_answers(
            answers,
            data.settings.model_dump()
        )

        return {
            "evaluations": evaluations
        }

    except Exception as e:

        raise HTTPException(
            status_code=502,
            detail="Unable to evaluate interview answers."
        ) from e
@app.post("/save-interview")
def save_interview(data: HistoryRequest):

    settings = data.settings
    evaluations = data.evaluations

    total = len(evaluations)

    if total != settings.question_count:
        raise HTTPException(
            status_code=400,
            detail="Invalid question count."
        )

    for item in evaluations:

        if (
            type(item.get("score")) is not int
            or not 0 <= item["score"] <= 10
            or item.get("status") not in ["Answered", "Skipped"]
            or (
                item["status"] == "Skipped"
                and item["score"] != 0
            )
        ):
            raise HTTPException(
                status_code=400,
                detail="Invalid evaluation data."
            )

    answered = sum(
        1 for item in evaluations
        if item["status"] == "Answered"
    )

    skipped = total - answered

    score = round(
        sum(item["score"] for item in evaluations)
        / (total * 10) * 100,
        2
    )

    connection = None
    cursor = None

    try:

        connection = get_connection()
        cursor = connection.cursor()

        query = """
        INSERT INTO interview_history (
            job_role,
            interview_type,
            difficulty,
            total_questions,
            answered_questions,
            skipped_questions,
            overall_score,
            evaluation_data
        )
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
        """

        values = (
            settings.job_role,
            settings.interview_type,
            settings.difficulty,
            total,
            answered,
            skipped,
            score,
            json.dumps(evaluations)
        )

        cursor.execute(query, values)

        connection.commit()

        return {
            "message": "Interview saved successfully",
            "interview_id": cursor.lastrowid
        }

    except mysql.connector.Error as e:

        raise HTTPException(
            status_code=500,
            detail="Unable to save interview."
        ) from e

    finally:

        if cursor is not None:
            cursor.close()

        if connection is not None:
            connection.close()

@app.get("/interview-history")
def get_interview_history():

    connection = None
    cursor = None

    try:

        connection = get_connection()

        cursor = connection.cursor(
            dictionary=True
        )

        cursor.execute("""
            SELECT *
            FROM interview_history
            ORDER BY created_at DESC, id DESC
        """)

        history = cursor.fetchall()

        for item in history:

            item["overall_score"] = float(
                item["overall_score"]
            )

            item["evaluation_data"] = json.loads(
                item["evaluation_data"]
            )

        return {
            "history": history
        }

    except mysql.connector.Error as e:

        raise HTTPException(
            status_code=500,
            detail="Unable to retrieve interview history."
        ) from e

    finally:

        if cursor is not None:
            cursor.close()

        if connection is not None:
            connection.close()