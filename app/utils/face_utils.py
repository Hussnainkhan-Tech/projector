import numpy as np
import face_recognition


def get_face_encoding(image_path):
    """Load image and return face encoding. Returns None if no face detected."""
    image = face_recognition.load_image_file(image_path)
    encodings = face_recognition.face_encodings(image)
    if encodings:
        return encodings[0]
    return None


def recognize_faces(image_np, known_encodings, known_students, tolerance=0.5):
    """
    Detect faces in image and match against known encodings.

    Args:
        image_np: numpy array of the image
        known_encodings: list of numpy arrays (face encodings)
        known_students: list of Student objects corresponding to encodings
        tolerance: face matching tolerance (lower = stricter)

    Returns:
        list of (student, face_location) tuples for matched faces
    """
    face_locations = face_recognition.face_locations(image_np)
    if not face_locations:
        return []

    face_encodings = face_recognition.face_encodings(image_np, face_locations)

    matched = []
    for face_encoding in face_encodings:
        matches = face_recognition.compare_faces(
            known_encodings, face_encoding, tolerance=tolerance
        )
        face_distances = face_recognition.face_distance(known_encodings, face_encoding)

        if True in matches:
            best_match_index = np.argmin(face_distances)
            if matches[best_match_index]:
                matched.append(known_students[best_match_index])

    return matched
