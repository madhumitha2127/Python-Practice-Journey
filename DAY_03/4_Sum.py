nums = list(map(int, input("Enter numbers: ").split()))
target=int(input("Enter the target value:"))
nums.sort()
result=[]
for i in range(len(nums)):
    if i>0 and nums[i] == nums[i-1]:
                continue
    for j in range(i+1,len(nums)):
        if j>i+1 and nums[j] == nums[j-1]:
                 continue
        for k in range(j+1,len(nums)):
            if k > j + 1 and nums[k] == nums[k - 1]:
                 continue
            for l in range(k+1,len(nums)):
                if l > k + 1 and nums[l] == nums[l - 1]:
                   continue
                total=nums[i]+nums[j]+nums[k]+nums[l]
                if total==target:
                    result.append([nums[i],nums[j],nums[k],nums[l]])
print(result)