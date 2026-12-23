def stock_portfolio_tracker():
    stock_prices = {
        "AAPL": 180,
        "TSLA": 250,
        "GOOGL": 140,
        "MSFT": 330,
        "AMZN": 135
    }

    print("Available Stocks and Prices (USD):")
    for stock, price in stock_prices.items():
        print(f"  {stock}: ${price}")

    portfolio = {}
    total_investment = 0

    while True:
        ticker = input("\nEnter stock symbol (or type 'done' to finish): ").upper().strip()
        if ticker == "DONE":
            break

        if ticker not in stock_prices:
            print("Stock not found. Please pick from the available list.")
            continue

        try:
            quantity = int(input(f"Enter quantity for {ticker}: "))
            if quantity <= 0:
                print("Quantity must be a positive number.")
                continue
        except ValueError:
            print("Please enter a valid whole number.")
            continue

        value = stock_prices[ticker] * quantity
        portfolio[ticker] = portfolio.get(ticker, 0) + quantity
        total_investment += value
        print(f"Added {quantity} x {ticker} (${value})")

    print("\n--- Portfolio Summary ---")
    summary_lines = []
    for ticker, qty in portfolio.items():
        val = stock_prices[ticker] * qty
        line = f"{ticker}: {qty} shares x ${stock_prices[ticker]} = ${val}"
        print(line)
        summary_lines.append(line)

    total_line = f"Total Investment Value: ${total_investment}"
    print(total_line)
    summary_lines.append(total_line)

    save = input("\nDo you want to save this report to a .txt file? (yes/no): ").lower().strip()
    if save == "yes":
        with open("portfolio_summary.txt", "w") as file:
            file.write("\n".join(summary_lines))
        print("Saved to portfolio_summary.txt!")

if __name__ == "__main__":
    stock_portfolio_tracker()