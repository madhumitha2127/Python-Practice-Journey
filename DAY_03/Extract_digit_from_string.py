s=input("Enter the string:")
digits=""
for char in s:
    if char.isdigit():
        digits+=char
print("The digits are:",digits)
#.join