import base64
import numpy as np
import cv2

def decode_frame(frame_string):

    image_data = frame_string.split(",")[1]

    image = base64.b64decode(image_data)

    nparr = np.frombuffer(image, np.uint8)

    frame = cv2.imdecode(nparr, cv2.IMREAD_COLOR)

    return frame