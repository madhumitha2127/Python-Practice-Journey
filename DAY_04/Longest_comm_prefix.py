text=input("Enter the words with spaces").split()
prefix=text[0]
for word in text[1:]:

    while not word.startswith(prefix) ==0:
        prefix=prefix[:-1]
print(prefix)
    
    

