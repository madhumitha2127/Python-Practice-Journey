arr1=list(map(int,input("Enter the elements of array1 with spaces ").split()))
arr2=list(map(int,input("Enter the elements of array2 with spaces ").split()))

set1=set(arr1)
set2=set(arr2)
print("The Union Elements are ",*set1.union(set2))