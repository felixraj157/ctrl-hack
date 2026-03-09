import cv2
import numpy as np
import random

def detect_video_deepfake(frame):

    frame = cv2.resize(frame,(224,224))
    frame = frame / 255.0

    # placeholder model
    score = random.uniform(0.6,0.95)

    return score