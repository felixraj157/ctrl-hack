from collections import deque
import numpy as np


class TemporalAnalyzer:

    def __init__(self, buffer_size=20):

        self.motion_history = deque(maxlen=buffer_size)
        self.blink_history = deque(maxlen=buffer_size)

    def update(self, motion, blink):

        self.motion_history.append(motion)
        self.blink_history.append(blink)

    def motion_consistency(self):

        if len(self.motion_history) < 5:
            return 0.5

        std = np.std(self.motion_history)

        if std > 0.05:
            return 0.8
        else:
            return 0.4

    def blink_pattern(self):

        if len(self.blink_history) == 0:
            return 0.5

        blink_rate = sum(self.blink_history) / len(self.blink_history)

        if 0.1 < blink_rate < 0.6:
            return 0.8
        else:
            return 0.4