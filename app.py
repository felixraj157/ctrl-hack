from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
import base64
import cv2
import numpy as np
import requests
import os
from dotenv import load_dotenv

from face_analysis import analyze_face, blink_score, motion_score
from authenticity_engine import compute_authenticity
from temporal_analysis import TemporalAnalyzer

# Load API key
load_dotenv()
HIVE_API_KEY = os.getenv("HIVE_API_KEY")

app = FastAPI()

# Enable React connection
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

previous_frame = None
temporal = TemporalAnalyzer()


class FrameInput(BaseModel):
    image: str


# Decode base64 image
def decode_image(base64_str):

    if "," in base64_str:
        base64_str = base64_str.split(",")[1]

    img_data = base64.b64decode(base64_str)
    nparr = np.frombuffer(img_data, np.uint8)

    return cv2.imdecode(nparr, cv2.IMREAD_COLOR)


# Send frame to Hive AI
def check_hive_deepfake(frame):

    url = "https://api.thehive.ai/api/v2/task/sync"

    headers = {
        "Authorization": f"Token {HIVE_API_KEY}"
    }

    _, buffer = cv2.imencode(".jpg", frame)

    files = {
        "media": ("frame.jpg", buffer.tobytes(), "image/jpeg")
    }

    data = {
        "models": "deepfake-detection"
    }

    try:

        response = requests.post(
            url,
            headers=headers,
            files=files,
            data=data
        )

        result = response.json()

        deepfake_score = result["output"][0]["classes"][0]["score"]

        return 1 - deepfake_score

    except:
        return 0.5


@app.post("/predict")
def predict(data: FrameInput):

    global previous_frame

    frame = decode_image(data.image)

    if frame is None:
        return {
            "authenticity_score": 0,
            "status": "Invalid Frame"
        }

    # Local detection
    face_score, face_box = analyze_face(frame)

    blink = blink_score(face_box)

    motion = motion_score(previous_frame, frame)

    previous_frame = frame

    temporal.update(motion, blink)

    motion_temporal = temporal.motion_consistency()

    blink_temporal = temporal.blink_pattern()

    # Hive AI deepfake detection
    hive_score = check_hive_deepfake(frame)

    # Combine scores
    score, status = compute_authenticity(
        face_score,
        blink_temporal,
        motion_temporal,
        hive_score
    )

    return {
        "authenticity_score": round(score, 2),
        "status": status
    }