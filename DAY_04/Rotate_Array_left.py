arr=list(map(int,input("Enter the elements with spaces ").split()))
k=int(input("Enter the rotation count"))
if len(arr)==0:
    print("The array is empty")
else:
    k=k%len(arr)
    left=0
    right=k-1
    while left<right:
      arr[left],arr[right]=arr[right],arr[left]
      left +=1
      right -=1

    left = k
    right = len(arr) - 1
    while left < right:
      arr[left], arr[right] = arr[right], arr[left]
      left += 1
      right -= 1
    left = 0
    right = len(arr) - 1

    while left < right:
      arr[left], arr[right] = arr[right], arr[left]
      left += 1
      right -= 1
    print("The totated array is ",arr)