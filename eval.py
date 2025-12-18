from stable_baselines3 import PPO
from gym_pybullet_drones.envs import HoverAviary
import time

env = HoverAviary(gui=True)
model = PPO.load("models/ppo_hover", device="cuda")

obs, _ = env.reset()

for _ in range(5000):
    action, _ = model.predict(obs, deterministic=True)
    obs, reward, terminated, truncated, _ = env.step(action)

    if terminated or truncated:
        obs, _ = env.reset()
    time.sleep(0.03)

env.close()

