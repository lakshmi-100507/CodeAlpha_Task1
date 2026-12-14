Task2_Stock_Portfolio.py

# Stock Portfolio Tracker

stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 420
}

total_investment = 0

print("===== STOCK PORTFOLIO TRACKER =====")

print("Available Stocks:", stock_prices)

while True:
    stock_name = input(
        "\nEnter stock name (or DONE to finish): "
    ).upper()

    if stock_name == "DONE":
        break

    if stock_name in stock_prices:

        quantity = int(input("Enter quantity: "))

        investment = stock_prices[stock_name] * quantity

        total_investment += investment

        print("Stock:", stock_name)
        print("Quantity:", quantity)
        print("Investment Value:", investment)

    else:
        print("Invalid stock name!")

print("\n===== PORTFOLIO SUMMARY =====")
print("Total Investment:", total_investment)

with open("portfolio.txt", "w") as file:
    file.write("Stock Portfolio Summary\n")
    file.write("Total Investment: " + str(total_investment))

print("Result saved successfully!")
