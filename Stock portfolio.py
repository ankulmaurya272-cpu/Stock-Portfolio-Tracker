# Stock Portfolio Tracker

stocks = {
    "AAPL": 180,
    "TSLA": 250,
    "MSFT": 330,
    "GOOGL": 140,
    "AMZN": 145
}

print("===== Stock Portfolio Tracker =====")

total = 0
result = ""

n = int(input("Enter number of stocks: "))

for i in range(n):
    name = input("Enter stock name: ").upper()
    qty = int(input("Enter quantity: "))

    if name in stocks:
        amount = stocks[name] * qty
        total = total + amount

        print(name, "=", amount)

        result = result + name + " : " + str(qty) + " shares = $" + str(amount) + "\n"

    else:
        print("Stock not found!")

print("--------------------------")
print("Total Investment = $", total)

file = open("portfolio.txt", "w")
file.write("Stock Portfolio\n")
file.write("------------------\n")
file.write(result)
file.write("\nTotal Investment = $" + str(total))
file.close()

print("Data saved in portfolio.txt")