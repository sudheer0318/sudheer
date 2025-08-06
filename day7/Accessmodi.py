class A:
    def __init__(self,a,b):
        self.a=a 
        self._b=b
    def show(self):
        print(self.a,self.__b)
ob=A(10,20)
ob.show()
print(ob.a)
print(ob.__b)            