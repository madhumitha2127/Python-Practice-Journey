s1=input("Enter first string")
s2=input("Enter second string")
dp=[0] * (len(s2)+1)#storing the matched
max_length=0#maximum length
end=0#match end index for str1 
for i in range(1,len(s1)+1): # +1 for 1-5
    for j in range(len(s2),0,-1): # reversing for backward as dp knows previous iterations 
        if s1[i-1]==s2[j-1]: #becuase python starts index at 0 
            dp[j] =dp[j-1]+1 # adding that new character also matches 
            if  dp[j] > max_length:
                max_length=dp[j]
                end=i
        else:
            dp[j]=0

result=s1[end-max_length:end]
print("Longest Common Substring:", result)
print("Length:", max_length)
