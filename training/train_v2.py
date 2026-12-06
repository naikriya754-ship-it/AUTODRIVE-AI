
import os
from stable_baselines3 import PPO
import os
import sys

sys.path.append(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
)

from stable_baselines3 import PPO
from environment.car_environment import CarEnvironment

# Create environment
env = CarEnvironment()

print("Starting AUTODRIVE AI V2 Training...")

# Create new PPO model
model = PPO(
    "MlpPolicy",
    env,
    verbose=1,
    learning_rate=0.0003,
    n_steps=2048,
    batch_size=64,
    gamma=0.99
)

# Train the AI
model.learn(total_timesteps=150000)

# Save V2 model separately
os.makedirs("models", exist_ok=True)

model.save("models/autodrive_ppo_v3") 

print("\nV2 Training Completed!")
print("New model saved successfully!")

env.close()
