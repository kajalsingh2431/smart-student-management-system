from flask import Flask, render_template, request, flash, redirect, url_for

from database import (
    add_student,
    get_students,
    delete_student,
    get_student_by_id,
    update_student,
    search_students,
    roll_exists
)
app = Flask(__name__)
app.secret_key = "student_management_secret_2026"
@app.route('/')
def home():
    return render_template('index.html')


@app.route('/add-student', methods=['GET', 'POST'])
def add_student_page():
    if request.method == 'POST':

        name = request.form['name'].strip()
        roll = request.form['roll'].strip()
        course = request.form['course'].strip()

        if not name or not roll or not course:
            flash("All fields are required!", "error")
            return redirect(url_for('add_student_page'))

        if roll_exists(roll):
            flash("Roll Number Already Exists!", "error")
            return redirect(url_for('add_student_page'))

        add_student(name, roll, course)

        flash("Student Added Successfully!", "success")
        return redirect(url_for('view_students'))

    return render_template('add_student.html')
@app.route('/view-students')
def view_students():
    students = get_students()

    return render_template(
        'view_students.html',
        students=students
    )

@app.route('/delete-student/<int:student_id>', methods=['POST'])
def delete_student_page(student_id):

    delete_student(student_id)

    return """
    <h2>Student Deleted Successfully!</h2>
    <a href="/view-students">Back to Students</a>
    """

@app.route('/edit-student/<int:student_id>', methods=['GET', 'POST'])
def edit_student(student_id):

    student = get_student_by_id(student_id)

    if student is None:
        return "Student not found", 404

    if request.method == 'POST':
        name = request.form['name']
        roll = request.form['roll']
        course = request.form['course']

        update_student(student_id, name, roll, course)

        return """
        <h2>Student Updated Successfully!</h2>
        <a href="/view-students">Back to Students</a>
        """

    return render_template('edit_student.html', student=student)

@app.route('/search')
def search():
    search_term = request.args.get('q', '')

    students = search_students(search_term)

    return render_template(
        'view_students.html',
        students=students
    )

if __name__ == '__main__':
    app.run(debug=True)
