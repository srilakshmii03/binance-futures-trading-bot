class MockBinanceClient:
    def __init__(self):
        self.connected = True 
    def connect(self):
        return "Connected to Binance Futures Testnet (MOCK)"