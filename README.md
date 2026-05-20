# Face Attendance System 🎯

Smart Attendance System jo Face Recognition technology use karta hai students ki attendance automatically mark karne ke liye.

## Features

- **Student Registration** - Name, Roll Number, Class, Program, Semester aur Photo add karein
- **Face Recognition Attendance** - Camera se face detect karein aur automatically attendance mark karein
- **Attendance Results** - Date-wise attendance record dekhein (Present/Absent)
- **Students List** - Sab registered students ki list dekhein

## Tech Stack

- **Backend**: Python, Flask, Flask-SQLAlchemy
- **Face Recognition**: face_recognition library (dlib-based)
- **Database**: SQLite
- **Frontend**: HTML5, Bootstrap 5, JavaScript
- **Camera**: WebRTC (browser camera access)

## Setup & Installation

### Prerequisites

- Python 3.8+
- CMake (for dlib compilation)
- A webcam/camera

### Install Steps

1. **Clone the repo**
   ```bash
   git clone <repo-url>
   cd face-attendance-system
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # Linux/Mac
   # OR
   venv\Scripts\activate     # Windows
   ```

3. **Install dependencies**
   ```bash
   pip install cmake
   pip install -r requirements.txt
   ```

4. **Run the app**
   ```bash
   python run.py
   ```

5. **Open browser**
   ```
   http://localhost:5000
   ```

## How It Works

1. **Register** - Student apni details (name, roll number, class, program, semester) aur photo upload karta hai
2. **Face Scan** - Attendance page pe camera se face detect hota hai
3. **Match & Mark** - Agar face registered student se match hota hai toh attendance "Present" mark ho jati hai
4. **Results** - Final result page pe date-wise sab students ka Present/Absent status dikhta hai

## Project Structure

```
face-attendance-system/
├── run.py                          # Entry point - app start karne ke liye
├── requirements.txt                # Python dependencies
├── README.md                       # Project documentation
├── .gitignore
│
├── app/                            # Main application package
│   ├── __init__.py                 # App factory (create_app)
│   ├── config.py                   # Configuration settings
│   │
│   ├── models/                     # Database Models
│   │   ├── __init__.py
│   │   ├── student.py              # Student model (name, roll, class, program, semester, photo, face_encoding)
│   │   └── attendance.py           # Attendance model (student_id, date, time, status)
│   │
│   ├── routes/                     # Route Blueprints
│   │   ├── __init__.py
│   │   ├── main.py                 # Home page route
│   │   ├── student.py              # Student registration & list routes
│   │   └── attendance.py           # Attendance marking & results routes
│   │
│   ├── utils/                      # Utility/Helper Functions
│   │   ├── __init__.py
│   │   ├── face_utils.py           # Face encoding & recognition functions
│   │   └── file_utils.py           # File upload & validation functions
│   │
│   ├── static/                     # Static Files
│   │   └── uploads/                # Student uploaded photos
│   │
│   └── templates/                  # HTML Templates
│       ├── base.html               # Base template (navbar, footer, styles)
│       ├── index.html              # Home page
│       ├── register.html           # Student registration form
│       ├── attendance.html         # Camera-based face detection
│       ├── results.html            # Attendance results (Present/Absent)
│       └── students.html           # All registered students list
│
└── instance/                       # Database files (auto-generated)
    └── attendance.db               # SQLite database
```

## Screenshots

### Home Page
The home page shows three main options: Register, Mark Attendance, and View Results.

### Registration
Fill in student details and upload a clear face photo.

### Attendance
Camera opens and detects face. If matched, attendance is marked as "Present".

### Results
Date-wise table showing all students with Present/Absent status.
