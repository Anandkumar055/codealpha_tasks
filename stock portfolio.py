def stock_tracker():
    # Hardcoded dictionary defining stock prices
    stock_prices = {
        "AAPL": 180.0,
        "TSLA": 250.0,
        "AMZN": 175.0,
        "MSFT": 420.0,
        "NVDA": 875.0
    }

    print("--- Stock Portfolio Tracker ---")
    print("Available stocks and prices:")
    for ticker, price in stock_prices.items():
        print(f" - {ticker}: ${price}")
    print("--------------------------------")

    portfolio = {}
    total_investment = 0.0

    # User inputs stock names and quantity
    while True:
        ticker = input("\nEnter stock ticker symbol to add (or type 'done' to finish): ").upper().strip()
        if ticker == 'DONE':
            break
        
        if ticker not in stock_prices:
            print(" Stock symbol not found in our directory. Please try again.")
            continue

        try:
            quantity = int(input(f"Enter the quantity of {ticker} you own: "))
            if quantity <= 0:
                print(" Quantity must be greater than 0.")
                continue
        except ValueError:
            print(" Invalid quantity. Please enter a whole number.")
            continue

        # Add or update portfolio
        portfolio[ticker] = portfolio.get(ticker, 0) + quantity

    # Calculate total investment value
    print("\n=== Your Portfolio Summary ===")
    summary_text = "Stock | Quantity | Current Price | Total Value\n"
    summary_text += "-" * 45 + "\n"

    for ticker, qty in portfolio.items():
        price = stock_prices[ticker]
        item_total = qty * price
        total_investment += item_total
        summary_text += f"{ticker:5} | {qty:8} | ${price:12.2f} | ${item_total:10.2f}\n"

    summary_text += "-" * 45 + "\n"
    summary_text += f"Total Portfolio Value: ${total_investment:.2f}\n"
    
    print(summary_text)

    # Optional file handling: Save results to a .txt file
    save_choice = input("Would you like to save this summary to a text file? (yes/no): ").lower().strip()
    if save_choice in ['yes', 'y']:
        try:
            with open("portfolio_summary.txt", "w") as file:
                file.write(summary_text)
            print(" Portfolio saved successfully to 'portfolio_summary.txt'!")
        except Exception as e:
            print(f" Error saving file: {e}")

if __name__ == "__main__":
    stock_tracker()