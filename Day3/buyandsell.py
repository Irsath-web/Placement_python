a = list(map(int, input("Enter prices: ").split()))

min_price = a[0]
max_profit = 0

for i in range(1, len(a)):
    if a[i] < min_price:
        min_price = a[i]

    profit = a[i] - min_price

    if profit > max_profit:
        max_profit = profit

print("Maximum Profit:", max_profit)