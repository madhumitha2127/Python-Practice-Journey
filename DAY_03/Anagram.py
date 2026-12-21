s1=input("Enter a 1st string:")
s2=input("Enter a 1st string:")
if len(s1)!=len(s2):
    print("Not Anagram")
else:
    frequency={}
    for char in s1:
        frequency[char]=frequency.get(char,0)+1
    for char in s2:
        if char not in frequency or frequency[char]==0:
            print("Not Anagram")
            break
        frequency[char] -=1
#sorted(s1)==sorted(s2)