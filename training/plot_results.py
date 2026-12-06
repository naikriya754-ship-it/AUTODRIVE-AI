
import matplotlib.pyplot as plt
import os

# AUTODRIVE AI V3 final evaluation results
episodes = 20
avoidances = 375
collisions = 0

successful_episodes = 20
failed_episodes = 0

os.makedirs("results", exist_ok=True)

# Graph 1: Obstacle Avoidance
plt.figure(figsize=(8, 5))
plt.bar(["Total Avoidances"], [avoidances])
plt.title("AUTODRIVE AI V3 - Obstacle Avoidance")
plt.ylabel("Number of Obstacles Avoided")
plt.savefig("results/obstacle_avoidance.png")
plt.close()

# Graph 2: Collision Analysis
plt.figure(figsize=(8, 5))
plt.bar(["Total Collisions"], [collisions])
plt.title("AUTODRIVE AI V3 - Collision Analysis")
plt.ylabel("Number of Collisions")
plt.savefig("results/collision_analysis.png")
plt.close()

# Graph 3: Overall Performance
plt.figure(figsize=(8, 5))
plt.bar(
    ["Successful Episodes", "Failed Episodes"],
    [successful_episodes, failed_episodes]
)
plt.title("AUTODRIVE AI V3 - Overall Performance")
plt.ylabel("Number of Episodes")
plt.savefig("results/overall_performance.png")
plt.close()

print("AUTODRIVE AI V3 graphs generated successfully!")
print("Episodes:", episodes)
print("Avoidances:", avoidances)
print("Collisions:", collisions)
