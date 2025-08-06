l,w=map(int,input().split())
for i in range(1,l+1):
    for j in range(1,w+1):
        if i==1 or i==l or j==1 or j==w:
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()





n=int(input())
for i in range(1, n + 1):
    num = []
    crr = i
    num.append(crr)
    for j in range(2, i+1):
        crr += (n - j + 1)
        num.append(crr)
    print(' '.join(map(str, num)))
