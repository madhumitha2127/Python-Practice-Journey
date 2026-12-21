
mapping={}
rev_mapping={}
s=input("Enter a first string:")
t=input("Enter a second string:")
if len(s) !=len(t):
    print("Not Isomorphic")
else:
    valid =True
    for char1,char2 in zip(s,t):
      if char1 in mapping and mapping[char1] !=char2:
         valid =False
         break
      if char2 in rev_mapping and rev_mapping[char2] !=char1:
         valid=False
         break
      mapping[char1]=char2
      rev_mapping[char2]=char1
    if valid:
       print("Isomorphic Strings")
    else:
       print("Not Isomorphic Strings")