# recursion means a function calling itself
# and it can be used to solve problems that can be broken down into smaller subproblems
# In every recursion there is a base condition and recursive function  
# If there is no base condition the function executes until max recursions depth exceeds

def f(n):
    if n == 0:
        return 1
    else:
        return n*f(n-1)
print()    