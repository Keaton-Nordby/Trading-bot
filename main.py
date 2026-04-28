from data import get_prices
from logic import generate_signals
from backtest import run

def main():
    symbol = input("Enter ticker (e.g. SPY, AAPL, TSLA): ").upper()

    # 1. GET DATA
    df = get_prices(symbol, limit=1000)

    # 2. GENERATE STRATEGY SIGNALS
    df = generate_signals(df)

    # 3. RUN BACKTEST
    metrics = run(df)

    print("\n===== STRATEGY METRICS =====")
    for k, v in metrics.items():
        print(f"{k}: {v}")

if __name__ == "__main__":
    main()