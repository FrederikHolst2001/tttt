import random

class WorldSimulator:
    def generate(self, data):
        worlds = []
        for _ in range(5):
            worlds.append({"scenario_volatility": random.random()})
        return worlds
