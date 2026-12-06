
from stable_baselines3 import PPO
from environment.car_environment import CarEnvironment

env = CarEnvironment()
model = PPO.load("models/autodrive_ppo")

episodes = 20
successful = 0
collisions = 0

for episode in range(episodes):

    observation, info = env.reset()
    episode_done = False

    while not episode_done:

        action, _ = model.predict(
            observation,
            deterministic=True
        )

        observation, reward, terminated, truncated, info = env.step(action)

        if terminated:
            collisions += 1
            episode_done = True

        elif reward >= 10:
            successful += 1

        if truncated:
            episode_done = True

    print(f"Episode {episode + 1} completed")

print("\nAUTODRIVE AI EVALUATION")
print("Total Episodes:", episodes)
print("Successful obstacle avoidances:", successful)
print("Collisions:", collisions)

total_events = successful + collisions

if total_events > 0:
    print("Obstacle Avoidance Rate:", (successful / total_events) * 100, "%")

env.close()


