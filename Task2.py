# Stock Portfolio Tracker

# Step 1: Hardcoded stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOG": 2700,
    "MSFT": 300,
    "AMZN": 3300
}

portfolio = {}
total_investment = 0

print("📊 Stock Portfolio Tracker")
print("Available stocks:", list(stock_prices.keys()))

# Step 2: Take user input
while True:
    stock = input("Enter stock name (or 'done' to finish): ").upper()
    
    if stock == "DONE":
        break
    
    if stock not in stock_prices:
        print("❌ Stock not available!")
        continue
    
    quantity = int(input(f"Enter quantity for {stock}: "))
    
    portfolio[stock] = portfolio.get(stock, 0) + quantity

# Step 3: Calculate total investment
print("\n📈 Your Portfolio:")
for stock, qty in portfolio.items():
    price = stock_prices[stock]
    value = price * qty
    total_investment += value
    print(f"{stock} - Quantity: {qty}, Price: {price}, Value: {value}")

print("\n💰 Total Investment Value:", total_investment)

# Step 4 (Optional): Save to file
with open("portfolio.txt", "w") as file:
    file.write("Stock Portfolio Summary\n")
    for stock, qty in portfolio.items():
        price = stock_prices[stock]
        value = price * qty
        file.write(f"{stock} - Qty: {qty}, Price: {price}, Value: {value}\n")
    file.write(f"\nTotal Investment: {total_investment}")

print("✅ Portfolio saved to portfolio.txt")
