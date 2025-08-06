'''a=[1,2,3,4]
for start in range(len(a)):            #start= 0 1 2 3 
    for end in range(start,len(a)):    #end= 0 1 2 3 
        for i in range(start,end+1):
            print(a[i],end='')
        print()    '''


#Program to print maximum sum in the given array..
a=list(map(int,input().split()))
ms=a[0]  # max sum
cs=0   #curr sum
for i in range(len(a)):
    cs+=a[i]
    if cs>ms:
        ms=cs
    if cs<0:
        cs=0
print(ms)            