import yfinance as yf

print("Downloading Apple data...\n")

apple = yf.Ticker("AAPL")

history = apple.history(period="1mo")

print(history.tail())

print("\nDone!")
