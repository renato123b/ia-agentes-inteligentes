
import random
from collections import deque

ACTIONS = ['LEFT', 'RIGHT', 'UP', 'DOWN', 'SUCK']

class RandomAgent:
    def __init__(self, rng=None):
        self.rng = rng or random.Random()

    def program(self, percept):
        if percept.tile_state == 1 and self.rng.random() < 0.5:
            return 'SUCK'
        return self.rng.choice(ACTIONS)

class SimpleReflexAgent:
    def __init__(self, width, height):
        self.width = width
        self.height = height
        path = []
        for y in range(height):
            xs = range(width) if y % 2 == 0 else range(width-1, -1, -1)
            for x in xs:
                path.append((x, y))
        self.path = deque(path)

    def program(self, percept):
        x, y = percept.x, percept.y
        if percept.tile_state == 1:
            return 'SUCK'
        if self.path and (self.path[0] == (x, y)):
            self.path.popleft()
        if not self.path:
            return 'NOOP'
        tx, ty = self.path[0]
        if tx < x:
            return 'LEFT'
        if tx > x:
            return 'RIGHT'
        if ty < y:
            return 'UP'
        if ty > y:
            return 'DOWN'
        return 'NOOP'
