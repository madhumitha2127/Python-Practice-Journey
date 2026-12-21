string_1 = input("Enter the word1:")
string_2 = input("Enter the word2:")

if string_1 and string_2:
    print("Both are same " if string_1.strip().lower() == string_2.strip().lower() else "Words are Different")
else:
    print("Enter valid words")
