import os
from flask import Blueprint, render_template, request, redirect, url_for, flash, current_app
from app import db
from app.models.student import Student
from app.utils.face_utils import get_face_encoding
from app.utils.file_utils import allowed_file, save_photo

student_bp = Blueprint("student", __name__)


@student_bp.route("/register", methods=["GET", "POST"])
def register():
    """Student registration - form with name, roll number, class, program, semester, photo."""
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        roll_number = request.form.get("roll_number", "").strip()
        student_class = request.form.get("student_class", "").strip()
        program = request.form.get("program", "").strip()
        semester = request.form.get("semester", "").strip()
        photo = request.files.get("photo")

        if not all([name, roll_number, student_class, program, semester]):
            flash("Sab fields fill karna zaroori hai!", "error")
            return redirect(url_for("student.register"))

        existing = Student.query.filter_by(roll_number=roll_number).first()
        if existing:
            flash("Yeh Roll Number pehle se registered hai!", "error")
            return redirect(url_for("student.register"))

        if not photo or photo.filename == "":
            flash("Photo upload karna zaroori hai!", "error")
            return redirect(url_for("student.register"))

        if not allowed_file(photo.filename):
            flash("Sirf PNG, JPG, JPEG photos allowed hain!", "error")
            return redirect(url_for("student.register"))

        filename, photo_path = save_photo(photo, roll_number)

        encoding = get_face_encoding(photo_path)
        if encoding is None:
            os.remove(photo_path)
            flash(
                "Photo mein face detect nahi hua! Clear face photo upload karein.",
                "error",
            )
            return redirect(url_for("student.register"))

        student = Student(
            name=name,
            roll_number=roll_number,
            student_class=student_class,
            program=program,
            semester=semester,
            photo_path=filename,
            face_encoding=encoding.tobytes(),
        )
        db.session.add(student)
        db.session.commit()

        flash(f"{name} successfully registered ho gaya!", "success")
        return redirect(url_for("student.register"))

    return render_template("register.html")


@student_bp.route("/students")
def students_list():
    """List all registered students."""
    students = Student.query.all()
    return render_template("students.html", students=students)
