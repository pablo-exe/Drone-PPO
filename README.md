# 🚁 Drone Reinforcement Learning (PyBullet)

This project trains a quadcopter to hover using **Proximal Policy Optimization (PPO)**  
inside a **PyBullet physics simulation**.

## 🧠 Algorithm
- PPO (Stable-Baselines3, PyTorch)

## 🌍 Environment
- Gymnasium
- gym-pybullet-drones
- PyBullet physics engine

## 🚀 How to run

### 1. Create virtual environment
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

### 2.Install gym-pybullet-drones
```git clone https://github.com/utiasDSL/gym-pybullet-drones.git
cd gym-pybullet-drones
pip install -e .
cd ..```


