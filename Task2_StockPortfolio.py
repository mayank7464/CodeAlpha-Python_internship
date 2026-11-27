# Stock Portfolio Tracker
# Dictionary containing stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 400,
    "AMZN": 170
}
portfolio = {}
total_investment = 0

print("====================================")
print("       STOCK PORTFOLIO TRACKER")
print("====================================")

print("\nAvailable Stocks and Prices:")

for stock, price in stock_prices.items():
    print(stock, ":", "$", price)

# Take stock details from user
while True:

    stock_name = input("\nEnter stock name (or 'done' to finish): ").upper()

    if stock_name == "DONE":
        break

    if stock_name not in stock_prices:
        print("Stock not available! Please choose from the list.")
        continue

    try:
        quantity = int(input("Enter quantity: "))

        if quantity <= 0:
            print("Please enter a positive quantity.")
            continue

    except ValueError:
        print("Please enter a valid whole number.")
        continue

    # Store stock and quantity
    portfolio[stock_name] = portfolio.get(stock_name, 0) + quantity

    # Calculate investment
    investment = stock_prices[stock_name] * quantity
    total_investment += investment

    print("Investment added:", "$", investment)

# Display portfolio summary
print("\n====================================")
print("          PORTFOLIO SUMMARY")
print("====================================")

for stock, quantity in portfolio.items():
    price = stock_prices[stock]
    investment = price * quantity

    print(stock, "| Quantity:", quantity,
          "| Price: $", price,
          "| Total: $", investment)

print("------------------------------------")
print("Total Investment: $", total_investment)

# Save portfolio in a text file
save = input("\nDo you want to save the result? (yes/no): ").lower()

if save == "yes":

    with open("portfolio.txt", "w") as f:

        f.write("STOCK PORTFOLIO TRACKER\n")
        f.write("=======================\n")

        for stock, quantity in portfolio.items():
            price = stock_prices[stock]
            investment = price * quantity

            f.write(
                f"{stock} | Quantity: {quantity} | "
                f"Price: ${price} | Total: ${investment}\n"
            )

        f.write("\nTotal Investment: $" + str(total_investment))

    print("Portfolio saved successfully in portfolio.txt")

else:
    print("Portfolio was not saved.")

print("\nThank you for using Stock Portfolio Tracker!")