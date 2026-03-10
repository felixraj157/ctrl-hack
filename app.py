from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
import base64
import cv2
import numpy as np

from face_analysis import analyze_face, blink_score, motion_score
from authenticity_engine import compute_authenticity

app = FastAPI()

# Enable CORS for React
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

previous_frame = None


class FrameInput(BaseModel):
    image: str


def decode_image(base64_str):

    if "," in base64_str:
        base64_str = base64_str.split(",")[1]

    img_data = base64.b64decode(base64_str)

    nparr = np.frombuffer(img_data, np.uint8)

    frame = cv2.imdecode(nparr, cv2.IMREAD_COLOR)

    return frame


@app.post("/predict")
def predict(data: FrameInput):

    global previous_frame

    frame = decode_image(data.image)

    if frame is None:
        return {"status": "Invalid frame"}

    face_score, face_box, face_count = analyze_face(frame)

    blink = blink_score(face_box)

    motion = motion_score(previous_frame, frame)

    previous_frame = frame

    score, status = compute_authenticity(
        face_score,
        blink,
        motion,
        face_count
    )

    face_data = None

    if face_box is not None:

        x, y, w, h = face_box

        face_data = {
            "x": int(x),
            "y": int(y),
            "w": int(w),
            "h": int(h)
        }

    return {
        "authenticity_score": round(score, 2),
        "status": status,
        "faces_detected": face_count,
        "face": face_data
    }