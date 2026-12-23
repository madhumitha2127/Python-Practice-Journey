text=input("Enter the string:")
frequency={}
for char in text:
    frequency[char]=frequency.get(char,0)+1
highest=max(frequency,key=frequency.get)
print("Maximum occuring character is",highest)
print("Frequency",frequency[highest])