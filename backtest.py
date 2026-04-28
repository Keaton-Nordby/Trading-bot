import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from logic import MLStrategy


class Backtester:
    def __init__(self, initial_cash=10000):
        self.initial_cash = initial_cash

    # -------------------------
    # RUN BACKTEST
    # -------------------------
    def run(self, prices):
        strat = MLStrategy()

        cash = self.initial_cash
        position = 0

        equity_curve = []
        returns = []
        trades = []

        benchmark = prices.copy()
        benchmark["returns"] = benchmark["price"].pct_change()
        benchmark["equity"] = self.initial_cash * (1 + benchmark["returns"].fillna(0)).cumprod()

        for i in range(len(prices)):
            price = prices["price"].iloc[i]

            strat.add_price(price)
            signal = strat.predict()

            strat.update()

            # position sizing
            qty = int(cash * 0.5 / price)

            action = 0

            if signal > 0.6 and cash > price:
                cash -= qty * price
                position += qty
                trades.append(1)
                action = 1

            elif signal < 0.4 and position > 0:
                cash += qty * price
                position -= qty
                trades.append(-1)
                action = -1

            equity = cash + position * price
            equity_curve.append(equity)

        return {
            "equity": equity_curve,
            "benchmark": benchmark["equity"].values,
            "prices": prices["price"].values,
            "trades": trades
        }

    # -------------------------
    # METRICS
    # -------------------------
    def metrics(self, equity, trades):
        equity = np.array(equity)
        returns = np.diff(equity) / equity[:-1]

        cagr = (equity[-1] / equity[0]) ** (252 / len(equity)) - 1
        sharpe = np.mean(returns) / (np.std(returns) + 1e-9) * np.sqrt(252)

        peak = np.maximum.accumulate(equity)
        drawdown = (equity - peak) / peak
        max_dd = np.min(drawdown)

        win_rate = len([t for t in trades if t > 0]) / max(len(trades), 1)

        return {
            "CAGR_%": cagr * 100,
            "Sharpe": sharpe,
            "Max_Drawdown_%": max_dd * 100,
            "Win_Rate": win_rate,
            "Trades": len(trades)
        }

    # -------------------------
    # EXPORT TRADES
    # -------------------------
    def export_trades(self, trades):
        df = pd.DataFrame({"trade": trades})
        df.to_csv("trade_journal.csv", index=False)

    # -------------------------
    # PLOT EQUITY
    # -------------------------
    def plot(self, equity, benchmark):
        plt.plot(equity, label="Strategy")
        plt.plot(benchmark, label="SPY Benchmark")
        plt.legend()
        plt.title("Equity Curve vs Benchmark")
        plt.show()