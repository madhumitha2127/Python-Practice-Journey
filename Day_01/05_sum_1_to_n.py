n=int(input("Enter the value to being sum upto to it from 1:"))
sum=0
for i in range(n+1):
    if n<0:
        print("Enter a valid number")
    else:
        sum+=i
print("The sum of",n,"is", sum)

    
