from __future__ import annotations
from dataclasses import dataclass
from typing import Any, Dict
import os, numpy as np

@dataclass
class DatasetSplits:
    train: Any
    val: Any
    test: Any

def load_dataset(root: str, splits: Dict[str, float]) -> DatasetSplits:
    os.makedirs(root, exist_ok=True)
    N = 100
    X = np.linspace(0, 1, N).reshape(-1, 1)
    y = (X[:,0] > 0.5).astype(int)
    n_train = int(N * splits.get("train_split", 0.8))
    n_val   = int(N * splits.get("val_split", 0.1))
    train = (X[:n_train], y[:n_train])
    val   = (X[n_train:n_train+n_val], y[n_train:n_train+n_val])
    test  = (X[n_train+n_val:], y[n_train+n_val:])
    return DatasetSplits(train=train, val=val, test=test)
