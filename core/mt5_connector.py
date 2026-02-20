import MetaTrader5 as mt5

class MT5Connector:
    def __init__(self):
        mt5.initialize()

    def get_market_data(self, symbols):
        data = {}
        for s in symbols:
            tick = mt5.symbol_info_tick(s)
            data[s] = tick
        return data

    def execute_trade(self, decision):
        print("Executing:", decision)
