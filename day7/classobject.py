#class--structural behaviour of the object
#object---the real world thing
#polymorphism----
#inheritance-----
#Encapsulation----
#Abstraction----

'''''#creating a class in python
class sample:
    def method1(self):
        ..............
        ..............
    def method2(self):
        ..............
        ..............    '''''


'''class sample:
    def fun(pig):
        print("RCE",id(self))
ob1=sample()
ob1.fun()
print(id(ob1))
ob2=sample()
ob2.fun()
print(id(ob2))'''



'''class maths:
    def __init__(self,a,b):
        self.a=a
        self.b=b 
    def add(self):
        print(self.a+self.b)    
    def sub(self):
        print(self.a-self.b)
ob=maths(10,20)            
ob.add()  # This will call the add method and print the sum of a and b'''



# Write a program to print the atm problem
class ATM:


# calling is pending




ob=ATM()
print("1.Deposit 2.Withdraw 3.Balance 4.Interest 5.Exit")
while True:
    n=int(input('enter 1 to 5:'))    
    if n==1:
        k=int(input('Enter amount:'))
        ob.dep(k)
    elif n==2:
        s=int(input("enter amount "))
        ob.wit(s)
    elif n==3:
        w=int(input("enter amount "))
        ob.bal(w)
    elif n==3:
        f=int(input("enter amount "))
        ob.inter(f)
    elif n==4:
        break
    else:
        print("Invalid")                