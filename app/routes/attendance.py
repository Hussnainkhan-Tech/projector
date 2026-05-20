import base64
import datetime
import io
import numpy as np
from PIL import Image
from flask import Blueprint, render_template, request, jsonify
from app import db
from app.models.student import Student
from app.models.attendance import Attendance
from app.utils.face_utils import recognize_faces

attendance_bp = Blueprint("attendance", __name__)


@attendance_bp.route("/attendance", methods=["GET"])
def attendance():
    """Attendance page - camera-based face detection."""
    return render_template("attendance.html")


@attendance_bp.route("/mark-attendance", methods=["POST"])
def mark_attendance():
    """API endpoint - receives captured image, detects face, marks attendance."""
    data = request.get_json()
    if not data or "image" not in data:
        return jsonify({"success": False, "message": "No image data received!"}), 400

    image_data = data["image"]
    if "," in image_data:
        image_data = image_data.split(",")[1]

    try:
        image_bytes = base64.b64decode(image_data)
        image = Image.open(io.BytesIO(image_bytes))
        image_np = np.array(image)

        if image_np.shape[2] == 4:
            image_np = image_np[:, :, :3]

        students = Student.query.all()
        if not students:
            return jsonify(
                {
                    "success": False,
                    "message": "Koi student registered nahi hai! Pehle register karein.",
                }
            )

        known_encodings = []
        known_students = []
        for student in students:
            if student.face_encoding:
                known_encodings.append(
                    np.frombuffer(student.face_encoding, dtype=np.float64)
                )
                known_students.append(student)

        if not known_encodings:
            return jsonify(
                {
                    "success": False,
                    "message": "Koi valid face encoding nahi mila!",
                }
            )

        matched_students = recognize_faces(image_np, known_encodings, known_students)

        if not matched_students:
            return jsonify(
                {
                    "success": False,
                    "message": "Face match nahi hua! Pehle register karein.",
                }
            )

        today = datetime.date.today()
        results = []

        for student in matched_students:
            existing_attendance = Attendance.query.filter_by(
                student_id=student.id, date=today
            ).first()

            if existing_attendance:
                results.append(
                    {
                        "name": student.name,
                        "roll_number": student.roll_number,
                        "status": "Already Marked",
                        "message": f"{student.name} ki attendance aaj pehle se mark hai!",
                    }
                )
            else:
                new_attendance = Attendance(student_id=student.id, status="Present")
                db.session.add(new_attendance)
                db.session.commit()
                results.append(
                    {
                        "name": student.name,
                        "roll_number": student.roll_number,
                        "status": "Present",
                        "message": f"{student.name} ki attendance mark ho gayi!",
                    }
                )

        return jsonify({"success": True, "students": results})

    except Exception as e:
        return jsonify({"success": False, "message": f"Error: {str(e)}"}), 500


@attendance_bp.route("/results")
def results():
    """Attendance results page - date-wise Present/Absent list."""
    date_str = request.args.get("date", "")
    if date_str:
        selected_date = datetime.datetime.strptime(date_str, "%Y-%m-%d").date()
    else:
        selected_date = datetime.date.today()

    all_students = Student.query.all()
    attendance_records = Attendance.query.filter_by(date=selected_date).all()
    present_ids = {record.student_id for record in attendance_records}

    results_data = []
    for student in all_students:
        is_present = student.id in present_ids
        attendance_record = next(
            (r for r in attendance_records if r.student_id == student.id), None
        )
        results_data.append(
            {
                "student": student,
                "status": "Present" if is_present else "Absent",
                "time": attendance_record.time.strftime("%I:%M %p")
                if attendance_record
                else "-",
            }
        )

    total = len(all_students)
    present = len(present_ids)
    absent = total - present

    return render_template(
        "results.html",
        results=results_data,
        selected_date=selected_date,
        total=total,
        present=present,
        absent=absent,
    )
