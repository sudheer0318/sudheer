
#####..........FUNCTION...............############
#sorted()
#len()
#max()
#min()
#sum()
#reversed()
#sorted()
#enumerate()
#list()
# map()
#filter()
#count()
#index()
#split()
#join()


#####.............METHODS..........########
#stringname.count(value)
#stringname.index(value)


##..change case methods.....

#stringname.upper()
#stringname.lower()
#stringname.swapcase()
#stringname.title()
#stringname.capitalize()

#............character methods.................#

#stringname.isalpha()
#stringname.isdigit()
#stringname.isalnum()
#stringname.islower()
#stringname.isupper()
#stringname.isspace()
#stringname.isnumeric()
#stringname.isdecimal()
#stringname.isidentifier()
#stringname.isprintable()
#stringname.startswith(value)
#stringname.endswith(value)

'''#.....................num char separate......................#
s=input()
d=''
alp=''
for i in s:
    if i.isalpha():
        alp=alp+i
    if i.isdigit():
        d=d+i
print("".join(sorted(alp)) + ''.join(sorted(d)))        '''


'''#input:aabacbabbc
#output:a4b4c2
s = input()
e=''
for i in s:
    if i not in e:
        e += i
for i in e:
    print(i, s.count(i), sep='', end='')  # Print each character followed by its count without spaces    '''


'''#.......................................................
 s=input() 
e=''
for i in s:
    if i.isupper():
        k=ord('A')+ord('Z')-ord(i)
        e+=chr(k)
'''
   
'''
##......program to separate odd and even indexed characters in a string....................##
n=input()
o=''
for i in range(1, len(n),2):
    o+=n[i]
e=''    
for i in range(0, len(n),2):
    e+=n[i]
print(o+e)   ''' 

"""
#...........Print the count of vowels and consonants in the given string, separated by space)
n=input()
v="aeiouAEIOU"
vc=0
cc=0
for char in n:
    if char.isalpha():
        if char in v:
            vc+=1
        else:
            cc+=1
print(vc,cc)  """


'''
n = input()
# Convert to lowercase to handle both cases uniformly
s = n.lower()

# Create a set to store unique letters
letters = set()

# Add each alphabetic character to the set
for char in s:
    if char.isalpha():
        letters.add(char)

# Check if we have all 26 letters
if len(letters) == 26:
    print("Yes")
else:
    print("No") '''

'''
# find the square strings in the given string
# ababababab = "square string" output =yes
#aabdbaddb= "not a square string" output = no

s = input().strip()

# Check if length is even
if len(s) % 2 != 0:
    print("No")
else:
    # Split string in half
    mid = len(s) // 2
    first_half = s[:mid]
    second_half = s[mid:]
    
    # Check if both halves are identical
    if first_half == second_half:
        print("Yes")
    else:
        print("No")'''


'''
s = input().strip()
count = 0  # Number of balanced substrings found
balance = 0  # Running balance: +1 for 'L', -1 for 'R'
for char in s:
    if char == 'L':
        balance += 1
    elif char == 'R':
        balance -= 1             # When balance becomes 0, we have a balanced substring
    if balance == 0:
        count += 1
print(count)'''


s = input()
stack = []
for char in s:
    if stack and ((stack[-1] == 'A' and char == 'B') or (stack[-1] == 'C' and char == 'D')):
        stack.pop()
    else:
        stack.append(char)
print(len(stack))





#converting upper case to lower case viceversa
# Read input string
s = input().strip()
res = ""
for char in s:
    if char.islower():
        res += char.upper()
    else:
        res += char.lower()
print(res)



# Checking the string contains the digit # Read the input string
s = input()
if s.isdigit():
    print("Yes")
else:
    print("No") 










































