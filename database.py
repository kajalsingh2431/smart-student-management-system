
import sqlite3

def create_table():
    conn = sqlite3.connect('students.db')
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            roll TEXT NOT NULL,
            course TEXT NOT NULL
        )
    """)

    conn.commit()
    conn.close()


def add_student(name, roll, course):
    conn = sqlite3.connect('students.db')
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO students (name, roll, course) VALUES (?, ?, ?)",
        (name, roll, course)
    )

    conn.commit()
    conn.close()
def roll_exists(roll):
    conn = sqlite3.connect('students.db')
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM students WHERE roll = ?",
        (roll,)
    )

    result = cursor.fetchone()
    conn.close()

    return result is not None

def get_students():
    conn = sqlite3.connect('students.db')
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM students")

    students = cursor.fetchall()

    conn.close()

    return students

def delete_student(student_id):
    conn = sqlite3.connect('students.db')
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM students WHERE id = ?",
        (student_id,)
    )

    conn.commit()
    conn.close()


def get_student_by_id(student_id):
    conn = sqlite3.connect('students.db')
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM students WHERE id = ?",
        (student_id,)
    )

    student = cursor.fetchone()
    conn.close()

    return student

def delete_student(student_id):
    conn = sqlite3.connect('students.db')
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM students WHERE id = ?",
        (student_id,)
    )

    conn.commit()
    conn.close()

def update_student(student_id, name, roll, course):
    conn = sqlite3.connect('students.db')
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE students
        SET name = ?, roll = ?, course = ?
        WHERE id = ?
    """, (name, roll, course, student_id))

    conn.commit()
    conn.close()

def search_students(search_term):
    conn = sqlite3.connect('students.db')
    cursor = conn.cursor()

    cursor.execute("""
        SELECT * FROM students
        WHERE name LIKE ? OR roll LIKE ?
    """, ('%' + search_term + '%',
          '%' + search_term + '%'))

    students = cursor.fetchall()
    conn.close()

    return students

create_table()
