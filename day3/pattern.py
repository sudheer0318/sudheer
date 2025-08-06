
n = int(input())
for i in range(n):
    l = []
    for j in range(i + 1):
        l.append(chr(ord('A') + j))          #A
    r = l[:-1]                               #ABA
    r.reverse()                              #ABCBA
    row = l + r
    print(' '.join(row))





'''n = int(input())
for i in range(n):
    s = n - i
    if s == 1:
        print('*')
    elif i == 0:
        print('*' * s)
    else:
        print('*' + ' ' * (s - 2) + '*')'''



