arr=list(map(int,input("Enter the elements with spaces:").split()))
# odd=[]
# even=[]
# for i in arr:
#     if i%2==0:
#         even.append(i)
#     else:
#         odd.append(i)
# print("The Even nos are ",even)
# print("The odd nos are",odd)
# # even = [x for x in arr if x % 2 == 0]
# # odd = [x for x in arr if x % 2 != 0]
i=0
j=0
while i<len(arr):
    if arr[i] % 2 ==0:
        arr[i], arr[j] = arr[j], arr[i]
        j+=1
           
    i+=1

print(arr)
