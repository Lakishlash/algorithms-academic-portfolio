from __future__ import annotations
import numpy as np

def random_baseline(num_actions: int, episodes: int, max_steps: int) -> dict:
    rewards = []
    for _ in range(episodes):
        ep_reward = 0.0
        for _ in range(max_steps):
            _ = np.random.randint(num_actions)
            ep_reward += 0.0
        rewards.append(ep_reward)
    return {"avg_return": float(np.mean(rewards))}
