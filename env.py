
import random
from dataclasses import dataclass

CLEAN = 0
DIRTY = 1

@dataclass
class Percept:
    x: int
    y: int
    tile_state: int

class Environment:
    def __init__(self, width=10, height=5, dirt_prob=0.3, seed=None):
        self.width = width
        self.height = height
        self.rng = random.Random(seed)
        self.grid = [[DIRTY if self.rng.random() < dirt_prob else CLEAN for _ in range(width)] for _ in range(height)]
        self.agent_x = 0
        self.agent_y = 0
        self.time = 0

    def in_bounds(self, x, y):
        return 0 <= x < self.width and 0 <= y < self.height

    def get_percept(self):
        return Percept(self.agent_x, self.agent_y, self.grid[self.agent_y][self.agent_x])

    def step(self, action):
        reward = 0
        cost = 1
        cleaned = 0

        if action == 'SUCK':
            if self.grid[self.agent_y][self.agent_x] == DIRTY:
                self.grid[self.agent_y][self.agent_x] = CLEAN
                reward += 10
                cleaned = 1
        elif action == 'LEFT' and self.in_bounds(self.agent_x - 1, self.agent_y):
            self.agent_x -= 1
        elif action == 'RIGHT' and self.in_bounds(self.agent_x + 1, self.agent_y):
            self.agent_x += 1
        elif action == 'UP' and self.in_bounds(self.agent_x, self.agent_y - 1):
            self.agent_y -= 1
        elif action == 'DOWN' and self.in_bounds(self.agent_x, self.agent_y + 1):
            self.agent_y += 1
        elif action == 'NOOP':
            cost = 0

        self.time += 1

        return {
            "time": self.time,
            "action": action,
            "x": self.agent_x,
            "y": self.agent_y,
            "reward": reward,
            "cost": cost,
            "cleaned": cleaned,
        }

    def dirt_count(self):
        return sum(self.grid[y][x] for y in range(self.height) for x in range(self.width))
