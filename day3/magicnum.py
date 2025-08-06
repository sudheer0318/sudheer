'''n=input()
while int(n)>=10:
    n=str(sum(int(i) for i in n))
if int(n)==1:
    print("Magic Number")       
else:
    print("Not a Magic Number")
'''
n=int(input())
while n>9:
    temp=n
    sum=0
    while temp:
        d=temp%10
        sum=sum+d
        temp=temp//10
    n=sum
if n==1:
    print("Magic Number")
else:
    print("Not a Magic Number")        

    
