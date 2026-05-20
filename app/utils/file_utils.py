import os
from flask import current_app
from werkzeug.utils import secure_filename


def allowed_file(filename):
    """Check if uploaded file has an allowed extension."""
    allowed = current_app.config["ALLOWED_EXTENSIONS"]
    return "." in filename and filename.rsplit(".", 1)[1].lower() in allowed


def save_photo(photo, roll_number):
    """
    Save uploaded photo to the uploads folder.

    Args:
        photo: FileStorage object from the form
        roll_number: student roll number (used in filename)

    Returns:
        filename string if saved successfully, None otherwise
    """
    filename = secure_filename(f"{roll_number}_{photo.filename}")
    upload_folder = current_app.config["UPLOAD_FOLDER"]
    photo_path = os.path.join(upload_folder, filename)
    photo.save(photo_path)
    return filename, photo_path
