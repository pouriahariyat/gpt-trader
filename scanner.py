import yfinance as yf

stocks = ["AAPL", "MSFT", "NVDA", "AMZN", "META"]

print("\n===== GPT Trader Scanner v1 =====\n")

for symbol in stocks:
    ticker = yf.Ticker(symbol)

    history = ticker.history(period="5d")

    last_close = history["Close"].iloc[-1]

    print(f"{symbol}: ${last_close:.2f}")

print("\nScan Complete.")
