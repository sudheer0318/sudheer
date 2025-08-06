#Exception handling
#type of errors
# 1. compile time error (syntax error)
# 2. run time error  (10/0, 10+hello) we can handle exception using : try, exect, else, finally block
# 3. logical error 


a=int(input())
b=int(input())
#print(a/b)  #a=5 , b=0 error zero division error
try:
    print(a/b)
    c=10+'rce'
except Exception as e:
    b=1
    print(a/b)
    print(e)