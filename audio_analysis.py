import numpy as np
import librosa

def analyze_audio(audio_path):
    """
    Returns audio authenticity score
    """

    try:
        y, sr = librosa.load(audio_path)

        # Extract features
        energy = np.mean(np.abs(y))

        spectral_centroid = np.mean(
            librosa.feature.spectral_centroid(y=y, sr=sr)
        )

        # Simple heuristic
        score = 0.5

        if energy > 0.01:
            score += 0.2

        if spectral_centroid > 2000:
            score += 0.2

        return min(score, 1.0)

    except:
        return 0.4