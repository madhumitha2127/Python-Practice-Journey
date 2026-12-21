numbers=list(map(int,input("Enter the values:").split()))
unique=set(numbers)
longest=0
for num in unique:
    if num-1 not in unique:
        current=num
        count=1
        while(current +1  in unique):
          current+=1
          count+=1
        if count>longest:
           longest = count


print("Longest Consecutive Sequence Length:",longest)
    
   