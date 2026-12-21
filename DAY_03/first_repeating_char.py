text=input("Enter the string:")
visited=set()
for char in text:
    if char not in visited:
        visited.add(char)
    elif char in visited:
        print("The first repeating character is",char)
        break
else: 
    print("There is no repeating character")
        

