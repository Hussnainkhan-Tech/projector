import datetime
from app import db


class Attendance(db.Model):
    """Attendance model - stores daily attendance records for students."""

    __tablename__ = "attendance"

    id = db.Column(db.Integer, primary_key=True)
    student_id = db.Column(db.Integer, db.ForeignKey("student.id"), nullable=False)
    date = db.Column(db.Date, default=datetime.date.today)
    time = db.Column(db.Time, default=lambda: datetime.datetime.now().time())
    status = db.Column(db.String(10), default="Present")

    def __repr__(self):
        return f"<Attendance {self.student_id} - {self.date} - {self.status}>"
