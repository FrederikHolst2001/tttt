from core.engine import QuantFundEngine
from core.config import load_config

if __name__ == "__main__":
    config = load_config()
    engine = QuantFundEngine(config)
    engine.run()
