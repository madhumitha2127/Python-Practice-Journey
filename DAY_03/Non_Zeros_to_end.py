Numbers=list(map(int,input("Enter the digits:").split()))
Non_zero=[]
Zero=[]
for i in Numbers:
    if i!=0:
        Non_zero.append(i)
    else:
        Zero.append(i)

Non_zero.extend(Zero)
Final_list=Non_zero
print("The final  formatted list is ",Final_list)
