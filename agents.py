import random

class BaseAgent:
    def __init__(self, name, env):
        self.name = name
        self.env = env
        x, y = random.randint(0, env.width-1), random.randint(0, env.height-1)
        self.env.place_agent(self, x, y)

    def act(self):
        raise NotImplementedError

class AgentA(BaseAgent):
    def act(self):
        dx, dy = random.choice([(0,1), (0,-1), (1,0), (-1,0)])
        print(f"{self.name} moves to ({dx},{dy})")
        self.env.move_agent(self, dx, dy)

class AgentB(BaseAgent):
    def act(self):
        dx = dy = random.choice([-1, 0, 1])
        print(f"{self.name} moves diagonally to ({dx},{dy})")
        self.env.move_agent(self, dx, dy)
