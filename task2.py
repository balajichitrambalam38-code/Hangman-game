stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "MSFT": 200,
    "GOOG": 150
}

portfolio = {}
total_investment = 0

print("Enter stock name and quantity (type 'done' to finish)\n")

while True:
    stock = input("Stock name: ").upper()

    if stock == "DONE":
        break

    if stock not in stock_prices:
        print("Stock not available!\n")
        continue

    quantity = int(input("Quantity: "))
    portfolio[stock] = quantity

print("\n--- Portfolio Summary ---")

for stock, quantity in portfolio.items():
    value = stock_prices[stock] * quantity
    total_investment += value
    print(f"{stock}: {quantity} shares × ${stock_prices[stock]} = ${value}")

print(f"\nTotal Investment Value: ${total_investment}")

save = input("\nSave result to file? (yes/no): ").lower()

if save == "yes":
    with open("portfolio.txt", "w") as file:
        file.write("Stock Portfolio Summary\n\n")
        for stock, quantity in portfolio.items():
            file.write(f"{stock}: {quantity} shares = ${stock_prices[stock] * quantity}\n")
        file.write(f"\nTotal Investment: ${total_investment}")

    print("Portfolio saved to portfolio.txt")
