n = int(input())
num = 1
for i in range(1, n + 1):
    for j in range(i):
        print(num, end=" ")
        num += 1
    print()

    
'''n = int(input())
num = n + 1

for i in range(1, n + 1):
    print(i, end="")
    for j in range(i - 1):
        print(" " + str(num), end="")
        num += 1
    print()'''