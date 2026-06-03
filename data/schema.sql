CREATE TABLE IF NOT EXISTS students (
    student_id TEXT PRIMARY KEY,
    name TEXT NOT NULL,
    score REAL NOT NULL,
    rank INTEGER,
    source_data TEXT
);
