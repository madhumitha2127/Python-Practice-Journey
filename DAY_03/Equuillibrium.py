n=int(input("Enter the array size:"))
arr=[]
for i in range(n):
    m=int(input(f"Enter the value of {i} element of the  array:"))
    arr.append(m)
print(arr)
current=0
left_sum=0
total_sum=sum(arr)
for i in range(len(arr)):
      
      current=arr[i]

      right_sum=total_sum-left_sum-current
      if left_sum==right_sum:
         print("Equillibrium index ",i)
      left_sum+=current
    
    
# arr = list(map(int, input("Enter array elements: ").split()))
# found = False
# for i in range(len(arr)):
#     left_sum = 0
#     right_sum = 0
#     for j in range(i):
#         left_sum += arr[j]
#     for j in range(i + 1, len(arr)):
#         right_sum += arr[j]
#     if left_sum == right_sum:
#         print("Equilibrium Index:", i)
#         found = True
# if not found:
#     print("No equilibrium index found")

