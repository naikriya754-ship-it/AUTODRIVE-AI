
from stable_baselines3 import PPO
from environment.car_environment import CarEnvironment

# Create the environment
env = CarEnvironment()

print("Starting AUTODRIVE AI Training...")

# Create PPO model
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
model.learn(total_timesteps=100000)

# Save the trained model
model.save("models/autodrive_ppo")

print("Training completed!")
print("Model saved successfully!")

env.close()

