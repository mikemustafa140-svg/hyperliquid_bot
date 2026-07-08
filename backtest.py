import time
import pandas as pd
from hyperliquid.info import Info
from hyperliquid.utils import constants
import config
import strategy
import market_structure as ms

BACKTEST_DAYS = 30
STARTING_CAPITAL = config.TOTAL_CAPITAL_USD

def fetch_historical_candles(info: Info, symbol: str, interval: str, days: int) -> pd.DataFrame:
    end_ts = int(time.time() * 1000)
    start_ts = end_ts - days * 24 * 60 * 60 * 1000
    raw = info.candles_snapshot(symbol, interval, start_ts, end_ts)
    if not raw:
        return pd.DataFrame()
    df = pd.DataFrame(raw)
    df["close"] = df["c"].astype(float)
    df["high"] = df["h"].astype(float)
    df["low"] = df["l"].astype(float)
    df["time"] = pd.to_datetime(df["t"], unit="ms")
    return df[["time", "high", "low", "close"]].reset_index(drop=True)

def main():
    info = Info(constants.MAINNET_API_URL, skip_ws=True)
    for symbol in config.SYMBOLS:
        print(f"Backtesting {symbol}")

if __name__ == "__main__":
    main()