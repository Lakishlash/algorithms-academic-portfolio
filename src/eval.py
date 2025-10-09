from __future__ import annotations
import numpy as np
from typing import Dict, List

def summarize_returns(returns: List[float]) -> Dict[str, float]:
    arr = np.array(returns, dtype=float)
    return {
        "avg_return": float(arr.mean() if arr.size else 0.0),
        "std_return": float(arr.std() if arr.size else 0.0),
        "min_return": float(arr.min() if arr.size else 0.0),
        "max_return": float(arr.max() if arr.size else 0.0),
    }
