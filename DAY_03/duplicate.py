numbers = list(map(int, input("Enter numbers: ").split()))
visited  = set()
duplicate = set()
for num in numbers:
    if num in visited:
        duplicate.add(num)
    else:
        visited.add(num)

if duplicate:
    print("Duplicate elements:", *duplicate)
else:
    print("No duplicates")

# duplicates = [num for num, count in frequency.items() if count > 1]