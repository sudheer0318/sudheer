#By using recursion we can add digits of a given number until it converts into a single digit.
def check(n , s=0):    #n=973   s=0
    if n == 0:         #973 ==0
        if s>9:
            return check(s,0)
    else:
        r= n % 10
        s= s+r                 #s=0+3 s=3+97%10 s=10
        return check(n//10,s)    
print(check(973))


#### write the program prime or not in recursion
def prime(n,i=2):   #n=7   i=2
    if n<2:          #7<2
        return False
    elif n==i:       #7==2
        return True
    elif n%i==0:       
        return False
    else:
        return prime(n, i+1)       #prime(7,i=3)
if prime(7):
    print("prime")  
else:
    print("Not a prime")      

