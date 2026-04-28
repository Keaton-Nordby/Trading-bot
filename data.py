from alpaca.data.historical import StockHistoricalDataClient
from alpaca.data.requests import StockBarsRequest
from alpaca.data.timeframe import TimeFrame
from dotenv import load_dotenv
import os
import pandas as pd

load_dotenv()

API_KEY = os.getenv("API_KEY")
API_SECRET = os.getenv("API_SECRET")

# ✅ THIS WAS MISSING
client = StockHistoricalDataClient(API_KEY, API_SECRET)


def get_prices(symbol: str, limit: int = 500):
    request = StockBarsRequest(
        symbol_or_symbols=[symbol],
        timeframe=TimeFrame.Day,
        limit=limit
    )

    bars = client.get_stock_bars(request)
    df = bars.df

    if isinstance(df.index, pd.MultiIndex):
        df = df.xs(symbol)

    df = df.reset_index()
    df = df.sort_values("timestamp")

    df = df.rename(columns={"close": "price"})

    return df[["timestamp", "price"]]