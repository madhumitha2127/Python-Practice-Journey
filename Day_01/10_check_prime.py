# n = int(input("Enter a number: "))
# factors = 0
# for i in range(1, n + 1):
#     if n % i == 0:
#         factors += 1
# if factors == 2:
#     print("Prime")
# else:
#     print("Not Prime")
n = int(input("Enter a number: "))
if n <= 1:
    print("Not Prime")
else:
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            print("Not Prime")
            break
    else:
        print("Prime")
