class AIRiskCommittee:
    def __init__(self, config):
        self.max_risk = config["max_risk_usd"]

    def approve(self, decision):
        return decision["action"] != "HOLD"
