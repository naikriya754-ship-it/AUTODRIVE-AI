
import gymnasium as gym
from gymnasium import spaces
import numpy as np


class CarEnvironment(gym.Env):

    def __init__(self):
        super().__init__()

        self.lanes = [270, 400, 530]

        # Actions: Left, Stay, Right
        self.action_space = spaces.Discrete(3)

        # Observations:
        # Car lane
        # Obstacle 1 lane and position
        # Obstacle 2 lane and position

        self.observation_space = spaces.Box(
            low=np.array([0, 0, -0.7, 0, -0.7], dtype=np.float32),
            high=np.array([1, 1, 1, 1, 1], dtype=np.float32),
            dtype=np.float32
        )

        self.max_steps = 1000

        self.reset()

    def get_observation(self):

        return np.array([
            self.car_lane / 2,
            self.obstacles[0]["lane"] / 2,
            self.obstacles[0]["y"] / 700,
            self.obstacles[1]["lane"] / 2,
            self.obstacles[1]["y"] / 700
        ], dtype=np.float32)

    def reset(self, seed=None, options=None):

        super().reset(seed=seed)

        self.car_lane = 1

        self.obstacles = [
            {
                "lane": int(self.np_random.integers(0, 3)),
                "y": -70
            },
            {
                "lane": int(self.np_random.integers(0, 3)),
                "y": -420
            }
        ]

        self.steps = 0

        return self.get_observation(), {}

    
    
    def step(self, action):
        self.steps += 1

        if action == 0:
            self.car_lane = max(0, self.car_lane - 1)
        elif action == 2:
            self.car_lane = min(2, self.car_lane + 1)

        reward = 0.1
        terminated = False
        truncated = False

        for obstacle in self.obstacles:
            obstacle["y"] += 8

        # Penalize staying in the obstacle's lane
        # when the obstacle is approaching.
            if (
                self.car_lane == obstacle["lane"]
                and 350 <= obstacle["y"] < 460
            ):
                reward -= 2

        # Collision detection
            if (
                self.car_lane == obstacle["lane"]
                and obstacle["y"] + 70 >= 530
                and obstacle["y"] <= 600
            ):
                reward = -200
                terminated = True
                break

        # Reward successful obstacle avoidance
            elif obstacle["y"] > 700:
                reward += 20
                obstacle["y"] = -70
                obstacle["lane"] = int(
                    self.np_random.integers(0, 3)
            )

        if self.steps >= self.max_steps:
            truncated = True

        return self.get_observation(), reward, terminated, truncated, {}
