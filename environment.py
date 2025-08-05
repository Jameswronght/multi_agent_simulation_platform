import numpy as np
import matplotlib.pyplot as plt

class Environment:
    def __init__(self, width, height):
        self.width = width
        self.height = height
        self.grid = np.zeros((height, width), dtype=int)
        self.positions = {}

    def place_agent(self, agent, x, y):
        self.positions[agent.name] = (x, y)
        self.grid[y, x] = 1

    def move_agent(self, agent, dx, dy):
        x, y = self.positions[agent.name]
        new_x, new_y = max(0, min(self.width-1, x + dx)), max(0, min(self.height-1, y + dy))
        self.grid[y, x] = 0
        self.grid[new_y, new_x] = 1
        self.positions[agent.name] = (new_x, new_y)

    def render(self):
        plt.imshow(self.grid, cmap='Greys')
        plt.title("Multi-Agent Grid")
        plt.pause(0.5)
        plt.clf()
