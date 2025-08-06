#inheritance
#aquring property from one class to another class
# class parent        super           base
# class child         sub             derived
#types of INHERITANCE
# 1. single--------
# 2. multilevel----
# 3. multiple------
# 4. hierarical----
# 5. hybrid--------
'''class A:
    def fun(self):
        print("Im in class A")
class B(A):
    def show(self): 
        print("Im in class B")   
class C(B):
    def show(self):
        print("Im in class C")
ob=C()
ob.show()
ob.fun()    '''

'''
class A:
    def __init__(self,a):
        self.a=a
    def fun(self):
        print("i am in class A")
class B(A):
    def show(self):
        print("i am in class B",self.a)
class C(B):
    def show(self):
        print("iam in class c",self.a)
ob=C()
ob.show()
ob.fun()'''     



# create a claas A such that it contains student information and create another class B it contains marks of the students 
     
class Info:
    def __init__(self,name,roll,branch):
        self.name=name
        self.roll=roll
        self.branch=branch
    def display(self):
        print("Student name",self.name)
        print("Student id:",self.roll)
        print("Student branch:",self.branch)
class marks(Info):
    def total(self,a,b,c):
        t=a+b+c
        self.display()
        print("total marks",t)
ob=marks('RCE',123,'CSE')           

         

