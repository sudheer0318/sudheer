#polymorphism TYPES
#Compile time polymorphism(method overloading)
#Runtime polymorphism(method overriding)
'''
class A:
    def add(self):
        print('Hi')
    def add(self,a) :
        print(a)
    def add(self,a,b) :
        print(a+b) 
    def add(self,a,b,c):
        print(a+b+c)
ob=A() 
ob.add()'''



'''
class A:
    def add(self,a=0,b=0,c=0):
        print(a+b+c)
ob=A()
ob.add()
ob.add(10)
ob.add(10,20) 
ob.add(10,20,30)    '''   


class A:
    def fun(self):
        print("i am in class A")
class B(A):
    def fun(self):
        print("I am in class B")
        super().fun()
ob=B()
ob.fun()        
