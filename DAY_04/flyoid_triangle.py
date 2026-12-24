# n = int(input("Enter rows: "))
# num = 1

# for i in range(n):
#     print(" " * (2 * (n-i-1)), end="")

#     for j in range(i+1):
#         if i == 0 or i == n-1 or j == 0 or j == i:
#             print(f"{num:<3}", end="")
#         else:
#             print("   ", end="")

#         num += 1

#     print()
n = int(input("Enter rows: "))
num = 1

for i in range(n):
    print(" " * (2 * (n-i-1)), end="")

    for j in range(i+1):
        print(f"{num:<3}", end="")
        num += 1

    print()