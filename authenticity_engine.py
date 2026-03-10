def compute_authenticity(face, blink, motion, face_count):

    score = (
        0.40 * face +
        0.30 * blink +
        0.30 * motion
    )

    if face_count > 1:
        return score, "Multiple Faces Detected"

    if score > 0.80:
        status = "Verified"

    elif score > 0.55:
        status = "Suspicious"

    else:
        status = "Deepfake"

    return score, status