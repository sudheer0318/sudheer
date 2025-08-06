N = int(input())
for i in range(1, N + 1):
                                   # Print left (descending) part
    for j in range(i, 0, -1):
        print(chr(64 + j), end='')
                                        # Print right (ascending) part
    for j in range(2, i + 1):
        print(chr(64 + j), end='')
    print()