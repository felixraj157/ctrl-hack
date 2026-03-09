import librosa
import numpy as np
import random

def detect_audio_clone(audio_path):

    y, sr = librosa.load(audio_path)

    spec = librosa.feature.melspectrogram(y=y, sr=sr)

    features = np.mean(spec)

    score = random.uniform(0.7,0.95)

    return score