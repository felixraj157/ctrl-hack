import cv2
import numpy as np

face_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
)

def analyze_face(frame):

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    faces = face_cascade.detectMultiScale(gray, 1.3, 5)

    if len(faces) == 0:
        return 0.2, None

    return 0.9, faces[0]


def blink_score(face_box):

    if face_box is None:
        return 0.3

    return 0.8


def motion_score(prev, current):

    if prev is None:
        return 0.5

    prev_gray = cv2.cvtColor(prev, cv2.COLOR_BGR2GRAY)
    curr_gray = cv2.cvtColor(current, cv2.COLOR_BGR2GRAY)

    if prev_gray.shape != curr_gray.shape:
        curr_gray = cv2.resize(curr_gray, (prev_gray.shape[1], prev_gray.shape[0]))

    diff = cv2.absdiff(prev_gray, curr_gray)

    motion = np.mean(diff)

    if motion > 5:
        return 0.8
    else:
        return 0.4