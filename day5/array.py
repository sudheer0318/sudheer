'''# sum of le
for i ift array and sum of right array
n = int(input())
a = list(map(int, input().split()))
b = []n range(n):
    left_sum = sum(a[:i])
    right_sum = sum(a[i+1:])
    b.append(abs(left_sum - right_sum))
print(' '.join(map(str, b)))

####MAXiMUM ELEMENT IN THE ARRAY
n = int(input())
arr = list(map(int, input().split()))
max = arr[0]
for i in range(1, n):
    if arr[i] > max:
        max= arr[i]
print(max)'''
#

'''######to write multiples of ten in back side
n = int(input())
arr = list(map(int, input().split()))
m = [x for x in arr if x % 10 == 0]
o = [x for x in arr if x % 10 != 0]
res = o + m
print(res)'''

'''a=list(map(int, input().split()))# 10 2 4 50 60 8
ten=[]
n=[]
for i in range(len(a)):
    if a[i]%10==0:
        ten.append(a[i])    
    else:
        n.append(a[i])
print(n+ten)  # [2, 4, 50, 60, 8, 10] if input is 10 2 4 50 60 8  '''          


'''# to know how many pairs ar there in a given array
a=list(map(int, input().split()))# 1 2 3 4 5
b=[]
for i in a:
    if i not in b:
        b.append(i)
count=0 
for i in b:
    k=a.count(i)//2
    count=count+k
print(count)'''
    
'''a=list(map(int, input().split()))
for i in range(len(a)):
    for j in range(i+1, len(a)):
        if a[i] > a[j]:
            b=a[j]
            break
    print(b, end= ' ') '''


'''''
r=int(input()) #3
c=int(input()) #3
k=[]
for i in range (r):
    a=list(map(int, input().split())) #1 2 3
    k.append(a)
print(k)    '''''

'''
r=int(input()) #3
c=int(input()) #3
m=[]
for i in range(r):
    sub=[]
    for j in range(c):
        n=int(input('Enter'))
        sub.append(n)
    m.append(sub)
print(m)  '''      

'''
r=int(input())    #3
c=int(input())    #3
a=[]
s1=0
s2=0
for i in range(r):
    b=list(map(int, input().split())) #1 2 3
    a.append(b)
for i in range(r):
    for j in range(c):
        if i==j:                     
            s1=s1+a[i][j]                      
        if i+j==r-1:                                    
            s2=s2+a[i][j]                                               
print(s1,s2)                                                                         
'''


