import time

class SelfRetrainer:
    def __init__(self, config):
        self.interval = config["retrain_interval_minutes"] * 60
        self.last = time.time()

    def maybe_retrain(self):
        if time.time() - self.last > self.interval:
            print("Retraining quant models...")
            self.last = time.time()
