from stable_baselines3 import PPO
from gym_pybullet_drones.envs import HoverAviary

env = HoverAviary(gui=False)

model = PPO(
    policy="MlpPolicy",
    env=env,
    verbose=1,
    learning_rate=3e-4,
    batch_size=256,
    n_steps=2048,
    gamma=0.99,
)

model.learn(total_timesteps=300_000)
model.save("models/ppo_hover")

env.close()
