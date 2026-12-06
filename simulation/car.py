
import pygame
import sys
import os

sys.path.append(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
)

from stable_baselines3 import PPO
from environment.car_environment import CarEnvironment

pygame.init()

WIDTH = 900
HEIGHT = 700

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("AUTODRIVE AI V3 - Smart Collision Avoidance")

clock = pygame.time.Clock()

# Colours
BLACK = (25, 25, 25)
WHITE = (255, 255, 255)
RED = (255, 50, 50)
BLUE = (0, 150, 255)
GREEN = (50, 220, 100)
YELLOW = (255, 210, 50)

font = pygame.font.Font(None, 28)
big_font = pygame.font.Font(None, 38)

# Load environment and trained V3 model
env = CarEnvironment()
model = PPO.load("models/autodrive_ppo_v3")

observation, info = env.reset()

episode = 1
avoidances = 0
collisions = 0
last_action = "START"

running = True

while running:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # AI prediction
    action, _ = model.predict(
        observation,
        deterministic=True
    )

    action = int(action)

    # SAFETY CONTROLLER
    danger_lanes = []

    for obstacle in env.obstacles:
        if 300 <= obstacle["y"] <= 600:
            danger_lanes.append(obstacle["lane"])

    # Predict the lane selected by PPO
    target_lane = env.car_lane

    if action == 0:
        target_lane = max(0, env.car_lane - 1)
    elif action == 2:
        target_lane = min(2, env.car_lane + 1)

    # Override unsafe decisions
    if target_lane in danger_lanes:

        safe_lanes = [
            lane for lane in range(3)
            if lane not in danger_lanes
        ]

        if safe_lanes:
            best_lane = min(
                safe_lanes,
                key=lambda lane: abs(lane - env.car_lane)
            )

            if best_lane < env.car_lane:
                action = 0
            elif best_lane > env.car_lane:
                action = 2
            else:
                action = 1

    # Final action
    actions = ["LEFT", "STAY", "RIGHT"]
    last_action = actions[action]

    # Move car
    observation, reward, terminated, truncated, info = env.step(action)

    # Count successful obstacle passes
    if reward >= 10:
        avoidances += 1

    # Count collisions
    if terminated:
        collisions += 1

    # Background
    screen.fill((35, 110, 55))

    # Road
    pygame.draw.rect(
        screen, BLACK,
        (220, 0, 360, HEIGHT)
    )

    # Lane markings
    pygame.draw.line(
        screen, WHITE,
        (340, 0), (340, HEIGHT), 4
    )

    pygame.draw.line(
        screen, WHITE,
        (460, 0), (460, HEIGHT), 4
    )

    # Draw blue car
    car_x = env.lanes[env.car_lane]

    pygame.draw.rect(
        screen, BLUE,
        (car_x - 20, 530, 40, 70),
        border_radius=8
    )

    # Draw both red obstacles
    for obstacle in env.obstacles:

        obstacle_x = env.lanes[obstacle["lane"]]
        obstacle_y = int(obstacle["y"])

        pygame.draw.rect(
            screen, RED,
            (obstacle_x - 20, obstacle_y, 40, 70),
            border_radius=5
        )

    # Dashboard
    pygame.draw.rect(
        screen, (20, 20, 20),
        (610, 0, 290, HEIGHT)
    )

    screen.blit(
        big_font.render("AUTODRIVE V3", True, GREEN),
        (630, 30)
    )

    details = [
        ("AI ACTION", last_action),
        ("EPISODE", str(episode)),
        ("AVOIDANCES", str(avoidances)),
        ("COLLISIONS", str(collisions)),
        ("OBSTACLES", "2 ACTIVE")
    ]

    y = 120

    for label, value in details:

        screen.blit(
            font.render(label, True, WHITE),
            (630, y)
        )

        screen.blit(
            big_font.render(value, True, YELLOW),
            (630, y + 30)
        )

        y += 105

    pygame.display.update()

    # Restart after episode ends
    if terminated or truncated:

        episode += 1
        observation, info = env.reset()

    clock.tick(30)

pygame.quit()
env.close()
