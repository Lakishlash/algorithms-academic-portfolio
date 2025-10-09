from __future__ import annotations
from dataclasses import dataclass
import numpy as np

@dataclass
class TileCoder:
    num_tilings: int
    tiles_per_dim: int

    def encode(self, x: np.ndarray) -> np.ndarray:
        x = np.asarray(x, dtype=float).reshape(-1)
        return np.concatenate([x, x**2])
