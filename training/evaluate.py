
import os
import sys
import csv

sys.path.append(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
)

from stable_baselines3 import PPO
from environment.car_environment import CarEnvironment

os.makedirs("results", exist_ok=True)

env = CarEnvironment()
model = PPO.load("models/autodrive_ppo")

TOTAL_EPISODES = 100

successful_episodes = 0
total_collisions = 0
total_avoidances = 0

results = []

print("\nAUTODRIVE AI EVALUATION STARTED")

for episode in range(1, TOTAL_EPISODES + 1):

    observation, info = env.reset()

    episode_avoidances = 0
    collision = False

    while True:

        action, _ = model.predict(
            observation, deterministic=True
        )

        observation, reward, terminated, truncated, info = env.step(action)

        if reward >= 10:
            episode_avoidances += 1
            total_avoidances += 1

        if terminated:
            collision = True
            total_collisions += 1

        if terminated or truncated:
            break

    if not collision:
        successful_episodes += 1

    results.append([
        episode,
        episode_avoidances,
        int(collision),
        int(not collision)
    ])

    print(
        f"Episode {episode}: "
        f"Avoidances = {episode_avoidances}, "
        f"Collision = {collision}"
    )

success_rate = successful_episodes / TOTAL_EPISODES * 100

# Save actual results
with open("results/evaluation_results.csv", "w", newline="") as file:

    writer = csv.writer(file)

    writer.writerow([
        "Episode",
        "Avoidances",
        "Collisions",
        "Success"
    ])

    writer.writerows(results)

print("\nAUTODRIVE AI FINAL EVALUATION")
print("Total Episodes:", TOTAL_EPISODES)
print("Successful Episodes:", successful_episodes)
print("Failed Episodes:", total_collisions)
print("Total Avoidances:", total_avoidances)
print("Success Rate:", round(success_rate, 2), "%")

print("\nResults saved to results/evaluation_results.csv")

env.close()

