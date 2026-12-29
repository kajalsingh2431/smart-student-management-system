import re
from flask import Flask, render_template, request, flash, redirect, url_for, make_response
import csv
from io import StringIO

from database import (
    add_student,
    get_students,
    delete_student,
    get_student_by_id,
    update_student,
    search_students,
    roll_exists,
    get_total_students,
    get_total_courses,
    get_recent_students,
   get_course_statistics
)

app = Flask(__name__)
app.secret_key = "student_management_secret_2026"

def validate_student_data(name, roll, course, email, phone):

    if not name or not roll or not course:
        return "Name, Roll Number and Course are required!"

    if len(name) > 100:
        return "Student name must be under 100 characters!"

    if len(roll) > 30:
        return "Roll number must be under 30 characters!"

    if email:
        email_pattern = r'^[^@\s]+@[^@\s]+\.[^@\s]+$'
        if not re.fullmatch(email_pattern, email):
            return "Please enter a valid email address!"

    if phone:
        clean_phone = re.sub(r'[\s-]', '', phone)

        if clean_phone.startswith('+91'):
            clean_phone = clean_phone[3:]

        if not re.fullmatch(r'[6-9]\d{9}', clean_phone):
            return "Enter a valid 10-digit Indian mobile number!"

    return None

@app.route('/')
def home():

    total_students = get_total_students()
    total_courses = get_total_courses()
    recent_students = get_recent_students()
    course_statistics = get_course_statistics()

    return render_template(
        'index.html',
        total_students=total_students,
        total_courses=total_courses,
        recent_students=recent_students,
        course_statistics=course_statistics
    )


@app.route('/add-student', methods=['GET', 'POST'])
def add_student_page():

    if request.method == 'POST':

        name = request.form['name'].strip()
        roll = request.form['roll'].strip()
        course = request.form['course'].strip()
        email = request.form.get('email', '').strip()
        phone = request.form.get('phone', '').strip()

        error = validate_student_data(name, roll, course, email, phone)

        if error:
            flash(error, "error")
            return redirect(url_for('add_student_page'))

        if roll_exists(roll):
            flash("Roll Number Already Exists!", "error")
            return redirect(url_for('add_student_page'))

        add_student(name, roll, course, email, phone)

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

    flash("Student Deleted Successfully!", "success")

    return redirect(url_for('view_students'))


@app.route('/student-details/<int:student_id>')
def student_details(student_id):

    student = get_student_by_id(student_id)

    if student is None:
        return "Student not found", 404

    return render_template(
        'student_details.html',
        student=student
    )


@app.route('/edit-student/<int:student_id>', methods=['GET', 'POST'])
def edit_student(student_id):

    student = get_student_by_id(student_id)

    if student is None:
        return "Student not found", 404

    if request.method == 'POST':

        name = request.form['name'].strip()
        roll = request.form['roll'].strip()
        course = request.form['course'].strip()
        email = request.form.get('email', '').strip()
        phone = request.form.get('phone', '').strip()

        error = validate_student_data(name, roll, course, email, phone)

        if error:
            flash(error, "error")
            return redirect(url_for('edit_student', student_id=student_id))

        if roll_exists(roll, exclude_id=student_id):
            flash("Roll Number Already Exists!", "error")
            return redirect(url_for('edit_student', student_id=student_id))

        update_student(student_id, name, roll, course, email, phone)

        flash("Student Updated Successfully!", "success")
        return redirect(url_for('view_students'))

    return render_template('edit_student.html', student=student)


      
@app.route('/search')
def search():

    search_term = request.args.get('q', '').strip()

    students = search_students(search_term)

    return render_template(
        'view_students.html',
        students=students
    )


@app.route('/export-csv')
def export_csv():

    students = get_students()

    output = StringIO()
    writer = csv.writer(output)

    writer.writerow([
        'ID',
        'Name',
        'Roll Number',
        'Course',
        'Email',
        'Phone',
        'Registered On'
    ])

    for student in students:
        writer.writerow(student)

    response = make_response(output.getvalue())

    response.headers['Content-Disposition'] = (
        'attachment; filename=student_records.csv'
    )
    response.headers['Content-Type'] = 'text/csv; charset=utf-8'

    return response

if __name__ == '__main__':
    app.run(host="0.0.0.0", port=5000, debug=True)
