from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import sqlite3
from datetime import datetime

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

class Feedback(BaseModel):
    name: str
    email: str
    registration_number: str
    department: str
    academic_year: str
    education_quality: int
    faculty_satisfaction: int
    infrastructure_rating: int
    improvements: str
    comments: str

def init_db():
    conn = sqlite3.connect('feedback.db')
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS feedback
                 (id INTEGER PRIMARY KEY AUTOINCREMENT,
                  name TEXT,
                  email TEXT,
                  registration_number TEXT,
                  department TEXT,
                  academic_year TEXT,
                  education_quality INTEGER,
                  faculty_satisfaction INTEGER,
                  infrastructure_rating INTEGER,
                  improvements TEXT,
                  comments TEXT,
                  submitted_at TIMESTAMP)''')
    conn.commit()
    conn.close()

init_db()

@app.post("/submit-feedback")
async def submit_feedback(feedback: Feedback):
    conn = sqlite3.connect('feedback.db')
    c = conn.cursor()
    c.execute('''INSERT INTO feedback 
                 (name, email, registration_number, department, academic_year, 
                  education_quality, faculty_satisfaction, infrastructure_rating, 
                  improvements, comments, submitted_at)
                 VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)''',
              (feedback.name, feedback.email, feedback.registration_number, 
               feedback.department, feedback.academic_year, feedback.education_quality, 
               feedback.faculty_satisfaction, feedback.infrastructure_rating,
               feedback.improvements, feedback.comments, datetime.now()))
    conn.commit()
    conn.close()
    return {"status": "success"}

@app.get("/", response_class=HTMLResponse)
async def read_form():
    with open("institution_feedback.html") as f:
        return f.read()

@app.get("/success.html", response_class=HTMLResponse)
async def success_page():
    with open("success.html") as f:
        return f.read()
