prices = list(map(int, input("Enter stock prices: ").split()))
if len(prices) < 2:
    print("At least 2 prices needed")
else:
    min_price=0
    max_profit=0
    for i in range(len(prices)):
        profit=prices[i]-min_price
        if profit>max_profit:
            max_profit=profit
        if prices[i] < min_price:
            min_price=prices[i]
    print("Maximum Profit:",max_profit)
# for j in range(i + 1, len(prices)):
#         profit = prices[j] - prices[i]