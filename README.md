# Smart Student Management System

A web-based Student Management System built using Python, Flask, SQLite, HTML and CSS.

## Features
- Add new students
- View all student records
- Edit student details
- Delete student records
- Search students by name or roll number
- Prevent duplicate roll numbers
- Validate empty form fields
- Store student records in SQLite database

## Technologies Used
- Python
- Flask
- SQLite
- HTML
- CSS
- Visual Studio Code

## Project Structure
```text
Smart-Student-Management/
├── app.py
├── database.py
├── students.db
├── templates/
│   ├── index.html
│   ├── add_student.html
│   ├── edit_student.html
│   └── view_students.html
├── static/
│   └── style.css
├── .gitignore
└── README.md
```

## How to Run the Project

1. Clone or download this repository.
2. Open the project folder in VS Code.
3. Create and activate a virtual environment.
4. Install Flask:

```bash
pip install flask
```

5. Run the application:

```bash
python app.py
```

6. Open your browser and visit:

```text
http://127.0.0.1:5000
```

## Purpose
This project was developed to practice Python programming, Flask web development, database operations and CRUD functionality.