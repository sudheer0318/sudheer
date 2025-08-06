'''name=input()
phn_num = int(input())
gender = input()
print(name, phn_num, gender)

#>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>...

rce=10
cse=12
aiml=14
csc=18
print(rce,cse,aiml,csc, sep="-",end="byee")#parameters of print function

#>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>...

name = input()
phn_num = int(input())
gender = input()
print(name,phn_num,gender,sep ="\n")

#>>>>>OPERATORS>>>>>>>>>>>>>>>>>>>>>>>>>>>>>....


# Arithmetic Operators
a=10
b=6
print(a+b,a-b,a*b,a/b,a**b,a//b,a%b,sep="\n")

#assignment operators
a = 10
print(a += 5)
print(a -= 5)
print(a*= 5)
print(a/= 5)   # +=,-=, *=,**=,>>=,<<=,&=,^=,...... are assignment operators

#logical operators

x=5
print(x>3 and x>10)  
print(x>3 or x>10)
print(not(x>3 and x>10))

# Comparison Operators
a = 10
b = 20
print(a == b)  # Equal to
print(a != b)  # Not equal to
print(a > b)   # Greater than
print(a < b)   # Less than
print(a >= b)  # Greater than or equal to
print(a <= b)  # Less than or equal to               

# Bitwise Operators
a = 7 # 1010 in binary
b = 4   # 0100 in binary
print(a & b)  # Bitwise AND
print(a | b)  # Bitwise OR
print(a ^ b)  # Bitwise XOR
print(~a)     # Bitwise NOT
print(a << 6)  # Left shift << no. of 0`s depends upon the shift value
print(a >> 2)  # Right shift                        

# Identity Operators

a = [1, 2, 3]   # List
b = a          # b is a reference to the same list as a
print(a is b)  # Identity check (True)
print(a is not b)  # Identity check (False)               

# Membership Operators
x = ["apple", "banana"]
print("banana" in x)
print("banana" not in x)'''


#Program to print the even index and odd index in a given string
'''a='sdfghjghjk'
print(a[1::2]+a[0::2])'''


#program to print the next vowel in the given string
'''a=input()
w="aeiouAEIOU"
for i in a:
    if i in w:
        k=w.index(i)
        d=d+w[k+i]
    else:
        d=d+i  '''  




    
