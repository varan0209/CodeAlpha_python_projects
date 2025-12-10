import csv

STOCK_PRICES = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOG": 140,
    "MSFT": 320,
    "AMZN": 130
}

def get_user_portfolio():
    """
    Ask the user to enter stock symbols and quantities.
    Returns a list of (symbol, quantity) pairs.
    """
    portfolio = []
    print("Enter your stock details. Type 'done' when you are finished.\n")
    print("Available stock symbols:", ", ".join(STOCK_PRICES.keys()), "\n")

    while True:
        symbol = input("Enter stock symbol (or 'done' to finish): ").strip().upper()

        if symbol == "DONE":
            break

        if symbol not in STOCK_PRICES:
            print("This stock is not in the price list. Please try again.\n")
            continue

        qty_input = input(f"Enter quantity of {symbol}: ").strip()
        if not qty_input.isdigit():
            print("Quantity must be a positive number. Please try again.\n")
            continue

        quantity = int(qty_input)
        portfolio.append((symbol, quantity))
        print(f"Added {quantity} share(s) of {symbol}.\n")

    return portfolio

def calculate_portfolio_value(portfolio):
    """
    Calculate the value of each stock and the total investment.
    Returns a list of detail dictionaries and the total value.
    """
    details = []
    total_value = 0

    for symbol, quantity in portfolio:
        price = STOCK_PRICES[symbol]
        value = price * quantity
        total_value += value

        details.append({
            "symbol": symbol,
            "quantity": quantity,
            "price": price,
            "value": value
        })

    return details, total_value

def display_portfolio(details, total_value):
    """
    Print a clean summary of the portfolio to the console.
    """
    print("\n========== PORTFOLIO SUMMARY ==========")
    for item in details:
        print(f"{item['symbol']}: Quantity = {item['quantity']}, "
              f"Price = {item['price']}, Value = {item['value']}")
    print("----------------------------------------")
    print(f"Total Investment Value: {total_value}")
    print("========================================\n")

def save_portfolio(details, total_value):
    """
    Ask the user if they want to save the portfolio to a text or CSV file.
    """
    choice = input("Do you want to save this summary to a file? (yes/no): ").strip().lower()
    if choice not in ["yes", "y"]:
        print("Okay, not saving the result.")
        return

    file_type = input("Enter 1 for .txt file or 2 for .csv file: ").strip()

    if file_type == "1":
        filename = "portfolio_summary.txt"
        with open(filename, "w") as f:
            f.write("PORTFOLIO SUMMARY\n")
            for item in details:
                f.write(f"{item['symbol']}: Quantity={item['quantity']}, "
                        f"Price={item['price']}, Value={item['value']}\n")
            f.write("----------------------------------------\n")
            f.write(f"Total Investment Value: {total_value}\n")
        print(f"Summary saved to {filename}")

    elif file_type == "2":
        filename = "portfolio_summary.csv"
        with open(filename, "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["Symbol", "Quantity", "Price", "Value"])
            for item in details:
                writer.writerow([item['symbol'], item['quantity'],
                                 item['price'], item['value']])
            writer.writerow([])
            writer.writerow(["Total", "", "", total_value])
        print(f"Summary saved to {filename}")
    else:
        print("Invalid choice. Not saving to any file.")

def main():
    print("========== STOCK PORTFOLIO TRACKER ==========")
    print("We are using a simple hardcoded stock price list for this project.\n")
    print("Price List:", STOCK_PRICES, "\n")

    portfolio = get_user_portfolio()

    if not portfolio:
        print("You did not enter any stocks. Exiting the program.")
        return

    details, total_value = calculate_portfolio_value(portfolio)
    display_portfolio(details, total_value)
    save_portfolio(details, total_value)

# Run the tracker only if this file is executed directly
if __name__ == "__main__":
    main()
