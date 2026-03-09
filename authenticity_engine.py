def compute_authenticity(face, blink, motion, ai):

    score = (
        0.25 * face +
        0.25 * blink +
        0.20 * motion +
        0.30 * ai
    )

    if score > 0.75:
        status = "Verified"
    elif score > 0.5:
        status = "Suspicious"
    else:
        status = "Deepfake"

    return score, status