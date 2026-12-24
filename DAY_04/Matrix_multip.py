# Get dimensions of Matrix A
r1, c1 = map(int, input("Enter rows and columns of Matrix A: ").split())

# Get Matrix A elements
print("Enter Matrix A elements:")
A = [list(map(int, input().split())) for _ in range(r1)]

# Get dimensions of Matrix B
r2, c2 = map(int, input("Enter rows and columns of Matrix B: ").split())

# Get Matrix B elements
print("Enter Matrix B elements:")
B = [list(map(int, input().split())) for _ in range(r2)]
# Check multiplication compatibility
if c1 != r2:
    print("It can't be multiplied")

else:
    # Create result matrix
    result = [[0] * c2 for _ in range(r1)]

    # Multiply the matrices
    for i in range(r1):
        for j in range(c2):
            for k in range(c1):
                result[i][j] += A[i][k] * B[k][j]

    # Display result
    print("Result Matrix:")
    for row in result:
        print(*row)