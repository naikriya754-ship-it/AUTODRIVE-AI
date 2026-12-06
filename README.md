# 🚗 AUTODRIVE AI V3
### A Self-Driving Car Simulation Using Reinforcement Learning

AUTODRIVE AI is a 2D self-driving car simulation that uses **Proximal Policy Optimization (PPO)**, a Reinforcement Learning algorithm, to learn obstacle avoidance and make intelligent driving decisions.

## 🎯 Project Overview

The project simulates an autonomous car navigating a three-lane road while avoiding moving obstacles. A PPO-trained agent selects driving actions to avoid collisions.

## ✨ Features

- 2D car simulation using Pygame
- Reinforcement Learning with PPO
- Three-lane road environment
- Two moving obstacles
- Intelligent lane-changing decisions
- Safety controller for collision avoidance
- Performance evaluation and visualizations

## 🛠️ Technologies Used

- Python
- Pygame
- Gymnasium
- Stable-Baselines3
- NumPy
- Matplotlib

## 🧠 Algorithm

**Proximal Policy Optimization (PPO)**

PPO is a Reinforcement Learning algorithm that trains an agent through interaction with an environment. The agent learns to select actions such as moving left, staying in the current lane, or moving right.

## 📊 Evaluation Results

| Metric | Result |
|---|---:|
| Episodes Tested | 20 |
| Total Obstacle Avoidances | 375 |
| Total Collisions | 0 |
| Collision-free Episodes | 20 |

These are the recorded results from the project's 20-episode simulation test.

## 📁 Project Structure

```text
AUTODRIVE AI/
├── environment/
│   └── car_environment.py
├── models/
│   ├── autodrive_ppo.zip
│   ├── autodrive_ppo_v2.zip
│   └── autodrive_ppo_v3.zip
├── results/
│   ├── obstacle_avoidance.png
│   ├── collision_analysis.png
│   ├── overall_performance.png
│   └── performance_report.txt
├── simulation/
│   └── car.py
├── training/
│   ├── train.py
│   ├── train_v2.py
│   ├── evaluate.py
│   ├── plot_results.py
│   └── generate_report.py
├── test.py
└── .gitignore
```

## ⚙️ Installation

Clone the repository:

```bash
git clone https://github.com/naikriya754-ship-it/AUTODRIVE-AI.git
```

Open the project folder:

```bash
cd AUTODRIVE-AI
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r training/requirements.txt
```

## ▶️ Run the Simulation

Run the following command from the project root:

```bash
python simulation/car.py
```

The Pygame window will display the autonomous car, moving obstacles, AI actions, avoidances and collision count.

## 🔮 Future Improvements

- More complex road environments
- Dynamic obstacle patterns
- Improved reinforcement learning training
- Real-time sensor simulation
- More advanced autonomous driving decisions

## 👩‍💻 Author

**Riya Naik**

B.Tech – Artificial Intelligence and Machine Learning

---

⭐ If you find this project interesting, feel free to explore the repository!
