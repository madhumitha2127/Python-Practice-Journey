# n=int(input("Enter the factorial no:"))
# fact_value =1
# for i in range(1,n+1):
#    fact_value=fact_value*i
#    print(fact_value)
def factorial(n):
   if n==1 or n==0:
    return 1
   return n* factorial(n-1)
n=int(input("Enter the factorial no:"))
print("The factorial of the given no is ",factorial(n))