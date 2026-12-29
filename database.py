
import sqlite3

DATABASE = "students.db"

def get_connection():
    return sqlite3.connect(DATABASE)

def create_table():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            roll TEXT NOT NULL,
            course TEXT NOT NULL,
            email TEXT,
            phone TEXT,
            registered_on TEXT
        )
    """)

    cursor.execute("PRAGMA table_info(students)")
    columns = [column[1] for column in cursor.fetchall()]

    if "email" not in columns:
        cursor.execute(
            "ALTER TABLE students ADD COLUMN email TEXT"
        )

    if "phone" not in columns:
        cursor.execute(
            "ALTER TABLE students ADD COLUMN phone TEXT"
        )

    if "registered_on" not in columns:
        cursor.execute(
            "ALTER TABLE students ADD COLUMN registered_on TEXT"
        )

    cursor.execute("""
        UPDATE students
        SET registered_on = CURRENT_TIMESTAMP
        WHERE registered_on IS NULL
    """)

    conn.commit()
    conn.close()

def add_student(name, roll, course, email="", phone=""):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO students
        (name, roll, course, email, phone, registered_on)
        VALUES (?, ?, ?, ?, ?, CURRENT_TIMESTAMP)
    """, (name, roll, course, email, phone))

    conn.commit()
    conn.close()

def get_students():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT * FROM students
        ORDER BY id ASC
    """)

    students = cursor.fetchall()
    conn.close()

    return students

def get_all_students():
    return get_students()

def delete_student(student_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM students WHERE id = ?",
        (student_id,)
    )

    conn.commit()
    conn.close()

def get_student_by_id(student_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM students WHERE id = ?",
        (student_id,)
    )

    student = cursor.fetchone()
    conn.close()

    return student

def update_student(
    student_id, name, roll, course, email="", phone=""
):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE students
        SET name = ?,
            roll = ?,
            course = ?,
            email = ?,
            phone = ?
        WHERE id = ?
    """, (name, roll, course, email, phone, student_id))

    conn.commit()
    conn.close()

def roll_exists(roll, exclude_id=None):
    conn = get_connection()
    cursor = conn.cursor()

    if exclude_id is not None:
        cursor.execute("""
            SELECT id FROM students
            WHERE roll = ? AND id != ?
        """, (roll, exclude_id))
    else:
        cursor.execute("""
            SELECT id FROM students
            WHERE roll = ?
        """, (roll,))

    result = cursor.fetchone()
    conn.close()

    return result is not None


def search_students(query):
    conn = get_connection()
    cursor = conn.cursor()

    search = "%" + query + "%"

    cursor.execute("""
        SELECT * FROM students
        WHERE name LIKE ?
        OR roll LIKE ?
        OR email LIKE ?
        OR phone LIKE ?
        ORDER BY id ASC
    """, (search, search, search, search))

    students = cursor.fetchall()
    conn.close()
    return students


def get_total_students():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM students")
    total = cursor.fetchone()[0]

    conn.close()
    return total

def get_total_courses():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT COUNT(DISTINCT course)
        FROM students
    """)

    total = cursor.fetchone()[0]

    conn.close()
    return total

def get_recent_students():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT * FROM students
        ORDER BY id DESC
        LIMIT 5
    """)

    students = cursor.fetchall()
    conn.close()

    return students

def get_course_statistics():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT course, COUNT(*)
        FROM students
        GROUP BY course
        ORDER BY course
    """)

    statistics = cursor.fetchall()
    conn.close()

    return statistics


def get_course_statics():
    return get_course_statistics()

create_table()
