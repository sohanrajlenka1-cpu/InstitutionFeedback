const express = require('express');
const sqlite3 = require('sqlite3').verbose();
const cors = require('cors');
const path = require('path');

const app = express();
app.use(cors());
app.use(express.json());
app.use(express.static(__dirname));

const db = new sqlite3.Database('feedback.db');

db.run(`CREATE TABLE IF NOT EXISTS feedback (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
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
    submitted_at DATETIME DEFAULT CURRENT_TIMESTAMP
)`);

app.post('/submit-feedback', (req, res) => {
    const { name, email, registration_number, department, academic_year, 
            education_quality, faculty_satisfaction, infrastructure_rating, 
            improvements, comments } = req.body;
    
    db.run(`INSERT INTO feedback (name, email, registration_number, department, 
            academic_year, education_quality, faculty_satisfaction, 
            infrastructure_rating, improvements, comments) 
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)`,
        [name, email, registration_number, department, academic_year, 
         education_quality, faculty_satisfaction, infrastructure_rating, 
         improvements, comments],
        (err) => {
            if (err) return res.status(500).json({ error: err.message });
            res.json({ status: 'success' });
        }
    );
});

app.listen(3000, () => console.log('Server running on http://localhost:3000'));
