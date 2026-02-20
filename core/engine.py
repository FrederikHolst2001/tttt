import time
from .mt5_connector import MT5Connector
from .ensemble_rl import EnsembleRL
from .portfolio_allocator import PortfolioAllocator
from .risk_committee import AIRiskCommittee
from .world_simulator import WorldSimulator
from .research_ai import ResearchAI
from .auto_deployer import AutoDeployer
from .self_retrainer import SelfRetrainer

class QuantFundEngine:

    def __init__(self, config):
        self.config = config
        self.mt5 = MT5Connector()
        self.ensemble = EnsembleRL(config)
        self.portfolio = PortfolioAllocator()
        self.risk_committee = AIRiskCommittee(config)
        self.simulator = WorldSimulator()
        self.research = ResearchAI()
        self.deployer = AutoDeployer()
        self.retrainer = SelfRetrainer(config)

    def run(self):
        print("V5 Autonomous Quant Fund AI Started")

        while True:
            data = self.mt5.get_market_data(self.config["symbols"])

            simulated_worlds = self.simulator.generate(data)

            new_strategies = self.research.discover(simulated_worlds)

            decision = self.ensemble.decide(data, new_strategies)

            allocation = self.portfolio.allocate(decision)

            decision["allocation"] = allocation

            if self.risk_committee.approve(decision):
                self.mt5.execute_trade(decision)

            self.deployer.evaluate_and_deploy(decision)

            self.retrainer.maybe_retrain()

            time.sleep(10)
