prices=list(map(int,input("Enter the elements with spaces :").split()))
total_profit=0
i=0
n=len(prices)
while i<n-1:
    while i< n-1 and prices[i]>=prices[i+1]:
        i+=1
    if i==n-1:
        break
    buying_price=prices[i]
    buying_date=i
    i+=1

    while i<n and prices[i]>=prices[i-1]:
        i+=1
    selling_price=prices[i-1]
    selling_day=i-1
    profit=selling_price-buying_price
    total_profit+=profit
    print("Buy at:",buying_price,"day",buying_date+1)
    print("Selling at:",selling_price,"day",selling_day+1)


    
