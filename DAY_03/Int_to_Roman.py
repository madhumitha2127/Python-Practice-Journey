Values=[1000,900,500,400,100,90,50,40,10,9,5,4,1]
Symbols=["M","CM","D","CD","C","XC","L","XL","X","IX","V","IV","I"]
num=int(input("Enter a number:"))
result=""

    
if num < 1 or num > 3999:
    print("Enter a number between 1 and 3999")
else:
  for i in range(len(Values)):
    while  num>=Values[i]:
            num-=Values[i]
            result+=Symbols[i]
  print(result)
