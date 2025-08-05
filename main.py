from environment import Environment
from agents import AgentA, AgentB

env = Environment(10, 10)
agents = [AgentA("A1", env), AgentB("B1", env)]

for step in range(20):
    print(f"--- Step {step} ---")
    for agent in agents:
        agent.act()
    env.render()
