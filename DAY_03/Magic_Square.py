Magic=[]
n=int(input("Enter the total size of the list:"))
for i in range(n):
 row=list(map(int,input("Enter the numbers with spacecs:").split()))
 Magic.append(row)
if n<=0 or any(len(row) !=n for row in Magic):
  print("This is not an magic square")
else:
 magic_sum=n*(n**2+1)//2
 all_numbers=set()
 for row in Magic:
   all_numbers.update(row)
 if all_numbers!=set(range(1,n*n+1)):
   print("This is not an magic square")
 else:
  valid = True 
  for row in Magic:
    if sum(row) !=magic_sum:
       valid = False
       break
  if valid:  
   for col in range(n):
    total=0
    for row in range(n):
     total+=Magic[row] [col]
    if total!=magic_sum:
     valid = False
     break
  if valid:
   main_diagonal=0
   other_diagonal=0
   for i in range(n):
    main_diagonal+=Magic[i][i]
    other_diagonal+=Magic[i][n-1-i]
   if main_diagonal != magic_sum or other_diagonal != magic_sum:
     valid = False
  if valid:
   print("This is a Magic Square of ",magic_sum)
  else:
   print("This is not a Magic Square") 
