from lumibot.brokers import Alpaca  # broker
from lumibot.backtesting import YahooDataBacktesting  # backtesting strategy
from lumibot.strategies.strategy import Strategy  # bot
from lumibot.traders import Trader
from datetime import datetime

from dotenv import load_dotenv
import os

load_dotenv()

API_KEY = os.getenv("API_KEY")
API_SECRET = os.getenv("API_SECRET")
BASE_URL = os.getenv("BASE_URL")


ALPACA_CREDS = {
    "API_KEY": API_KEY,
    "API_SECRET": API_SECRET,
    "BASE_URL": BASE_URL,
    "PAPER": True,
}


class MLTrader(Strategy):
    def initialize(self):
        pass

    def on_trading_iteration(self):
        pass
