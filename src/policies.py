from __future__ import annotations
from dataclasses import dataclass
import numpy as np

@dataclass
class EpsilonGreedy:
    epsilon: float

    def act(self, q_vals: np.ndarray) -> int:
        if np.random.rand() < self.epsilon:
            return np.random.randint(len(q_vals))
        return int(np.argmax(q_vals))
