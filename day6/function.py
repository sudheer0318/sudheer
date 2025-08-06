# Code reusability
# types of functions
#1. user defined
#2. pre defined
#3. anonymus fun ex.. lamda
#USER DEFINED FUNCTION................
#   by using def we can create user defined function
    # syntax: def fun_name(argumentslist):
    #        .................
    #        .................
    #         return_type
# Arguments nothing are inputs passing through a function
#types   1. Actual arg  (used in a function calling)
    #     2. Formal arg (used in a function definition)
# arg types based on actual arg
# 1. Required arg
# 2. Default arg
# 3. Keyword arg
# 4. Variable length arg (arbitary arg)


######################..............................#####################################
def avg(x,y,z):
    return (x+y+z)/3
#######
a=int(input())
b=int(input())
c=int(input())  
print(avg(a,b,c))  # function calling
