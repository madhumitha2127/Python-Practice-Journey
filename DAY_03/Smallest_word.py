string = input("Enter the senteces:").split()
result=min(string,key=len)
print("The smallest word in the setence is ",result)