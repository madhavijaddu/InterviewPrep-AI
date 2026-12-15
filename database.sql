CREATE DATABASE IF NOT EXISTS interviewprep_db;

USE interviewprep_db;

CREATE TABLE IF NOT EXISTS interview_history (
    id INT AUTO_INCREMENT PRIMARY KEY,
    job_role VARCHAR(100) NOT NULL,
    interview_type VARCHAR(30) NOT NULL,
    difficulty VARCHAR(30) NOT NULL,
    total_questions INT NOT NULL,
    answered_questions INT NOT NULL,
    skipped_questions INT NOT NULL,
    overall_score DECIMAL(5,2) NOT NULL,
    evaluation_data JSON NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);