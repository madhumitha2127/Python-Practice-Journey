# n = int(input("Enter number of rows: "))
# previous = [1]
# print(previous)
# for i in range(1, n):
#     current = [1]
#     for j in range(len(previous) - 1):
#         current.append(previous[j] + previous[j + 1])

#     current.append(1)
#     print(current)
#     previous = current

from math import comb

n = int(input("Enter number of rows: "))

for i in range(n):
    row = []

    for j in range(i + 1):
        row.append(comb(i, j))

    print(row)