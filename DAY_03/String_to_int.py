
string = input("Enter the string: ")

result = 0
sign = 1
start = 0

if string == "":
    print("Invalid string")

else:
    if string[0] == "-":
        sign = -1
        start = 1

    if start == len(string):
        print("Invalid input")

    else:
        valid = True

        for i in range(start, len(string)):
            if string[i] < '0' or string[i] > '9':
                valid = False
                break
        
        if not valid:
            print("Invalid input")

        else:
            for i in range(start, len(string)):
                digit = ord(string[i]) - ord('0')
                result = result * 10 + digit

            result = result * sign
            print(result)
