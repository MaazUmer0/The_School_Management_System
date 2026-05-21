import sqlite3

DB_NAME = "school.db"

def connect():
    conn = sqlite3.connect(DB_NAME)
    conn.execute("PRAGMA foreign_keys = ON")  # Enable foreign key support
    return conn


def create_tables():
    conn = connect()
    cursor = conn.cursor()

    # Create Classes Table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS classes (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        class_name TEXT UNIQUE NOT NULL
    )
    """)

    # Students Table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS students (
        id INTEGER PRIMARY KEY AUTOINCREMENT,  -- global unique ID
        roll_no INTEGER NOT NULL,              -- class-wise roll number
        name TEXT NOT NULL,
        father_name TEXT NOT NULL,
        class_id INTEGER NOT NULL,
        leaves INTEGER DEFAULT 0,
        presents INTEGER DEFAULT 0,
        contact TEXT,
        address TEXT,
        monthly_fee REAL NOT NULL,
        last_paid_month TEXT,
        FOREIGN KEY (class_id) REFERENCES classes(id) ON DELETE CASCADE,
        UNIQUE(class_id, roll_no)
     )
    """)

# Teachers Table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS teachers (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        father_name TEXT NOT NULL,
        class_id INTEGER NOT NULL UNIQUE,
        leaves INTEGER DEFAULT 0,
        presents INTEGER DEFAULT 0,
        contact TEXT,
        address TEXT,
        monthly_salary REAL NOT NULL,
        last_salary_paid_month TEXT,
        FOREIGN KEY (class_id) REFERENCES classes(id) ON DELETE CASCADE
    )
    """)

        # Create Fees Table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS fees (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        student_id INTEGER NOT NULL,
        amount REAL NOT NULL,
        date TEXT NOT NULL,
        FOREIGN KEY (student_id) REFERENCES students(id) ON DELETE CASCADE
    )
    """)

    # Create Salary Table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS salary (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        teacher_id INTEGER NOT NULL,
        amount REAL NOT NULL,
        date TEXT NOT NULL,
        FOREIGN KEY (teacher_id) REFERENCES teachers(id) ON DELETE CASCADE
    )
    """)

    conn.commit()
    conn.close()