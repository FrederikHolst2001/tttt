import random

class EnsembleRL:
    def __init__(self, config):
        self.n_agents = config["ensemble_agents"]

    def decide(self, data, strategies):
        votes = []
        for _ in range(self.n_agents):
            votes.append({
                "action": random.choice(["BUY","SELL","HOLD"]),
                "confidence": random.random()
            })
        return max(votes, key=lambda x: x["confidence"])
