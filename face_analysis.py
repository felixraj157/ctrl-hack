import cv2
import numpy as np

# Load Haar Cascade face detector
face_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
)


def analyze_face(frame):

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    faces = face_cascade.detectMultiScale(
        gray,
        scaleFactor=1.3,
        minNeighbors=5,
        minSize=(30, 30)
    )

    face_count = len(faces)

    if face_count == 0:
        return 0.2, None, face_count

    (x, y, w, h) = faces[0]

    return 1.0, (x, y, w, h), face_count


def blink_score(face_box):

    if face_box is None:
        return 0.3

    return 1.0


def motion_score(prev, current):

    if prev is None:
        return 0.5

    prev_gray = cv2.cvtColor(prev, cv2.COLOR_BGR2GRAY)
    curr_gray = cv2.cvtColor(current, cv2.COLOR_BGR2GRAY)

    if prev_gray.shape != curr_gray.shape:
        curr_gray = cv2.resize(
            curr_gray,
            (prev_gray.shape[1], prev_gray.shape[0])
        )

    diff = cv2.absdiff(prev_gray, curr_gray)

    motion = np.mean(diff)

    if motion > 5:
        return 1.0
    else:
        return 0.7