import face_recognition
import numpy as np
import cv2

known_face = None


def register_face(frame):

    global known_face

    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    encodings = face_recognition.face_encodings(rgb)

    if len(encodings) > 0:
        known_face = encodings[0]
        return True

    return False


def verify_face(frame):

    global known_face

    if known_face is None:
        return 0.5

    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    encodings = face_recognition.face_encodings(rgb)

    if len(encodings) == 0:
        return 0.2

    match = face_recognition.compare_faces([known_face], encodings[0])

    if match[0]:
        return 1.0
    else:
        return 0.2