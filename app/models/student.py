import datetime
from app import db


class Student(db.Model):
    """Student model - stores registered student information and face encoding."""

    __tablename__ = "student"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    roll_number = db.Column(db.String(50), unique=True, nullable=False)
    student_class = db.Column(db.String(50), nullable=False)
    program = db.Column(db.String(100), nullable=False)
    semester = db.Column(db.String(20), nullable=False)
    photo_path = db.Column(db.String(200), nullable=False)
    face_encoding = db.Column(db.LargeBinary, nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.datetime.utcnow)

    attendances = db.relationship("Attendance", backref="student", lazy=True)

    def __repr__(self):
        return f"<Student {self.name} ({self.roll_number})>"
