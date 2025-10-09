from __future__ import annotations
from dataclasses import dataclass
from typing import Any, Dict
import yaml, os

@dataclass
class Config:
    raw: Dict[str, Any]

    @staticmethod
    def load(path: str = "config.yaml") -> "Config":
        if not os.path.exists(path):
            raise FileNotFoundError(f"Config file not found: {path}")
        with open(path, "r") as f:
            raw = yaml.safe_load(f)
        return Config(raw=raw)

    def get(self, dotted: str, default=None):
        node = self.raw
        for key in dotted.split('.'):
            node = node.get(key, {})
        return node or default
