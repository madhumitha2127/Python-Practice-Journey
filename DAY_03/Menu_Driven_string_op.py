while True:
    print("\n----- STRING OPERATIONS -----")
    print("1. Find string length")
    print("2. Convert to uppercase")
    print("3. Convert to lowercase")
    print("4. Reverse the string")
    print("5. Count vowels")
    print("6. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 6:
        print("Exiting...")
        break

    elif choice in (1, 2, 3, 4, 5):
        string = input("Enter a string: ")

        if choice == 1:
            print("Length:", len(string))

        elif choice == 2:
            print("Uppercase:", string.upper())

        elif choice == 3:
            print("Lowercase:", string.lower())

        elif choice == 4:
            print("Reversed:", string[::-1])

        elif choice == 5:
            count = 0
            for char in string.lower():
                if char in "aeiou":
                    count += 1
            print("Vowel count:", count)

    else:
        print("Invalid choice")