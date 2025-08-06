class stack:
    def __init__(self):
        self.stack=[]
    def push(self,a):
        if len(self.stack)==5:
            print('Stack is OVERFLOW') 
            return
        self.stack.append(a)
        print(a,'is pushed into the stack')
    def POP(self):
        if len(self.stack)==0:
            print('Stack is underflow')
            return
        k=self.stack.pop()
        print(k,'is popped from stack')
    def display(self) :
        print('Elements in stack are',self.stack )   
l=stack()      
print('1.push 2.pop 3.display')
while True:
    n=int(input('Enter 1 - 3:'))
    if n==1:
        m=int(input("Enter elemnt to push:"))
        l.push(m) 
    elif n==2:
        l.POP()
    elif n==3:
        l.display()
    else:
        break           



'''class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class Stack:
    def __init__(self):
        self.top = None

    def push(self, a):
        ne= Node(a)
        ne.next = self.top
        self.top = ne

    def pop(self):
        if self.top is None:
            print("Stack Underflow")
            return None
        popped = self.top.data
        self.top = self.top.next
        return popped

    def peek(self):
        if self.top is None:
            print("Stack is empty")
            return None
        return self.top.data

    def is_empty(self):
        return self.top is None

s = Stack()
s.push(10)
s.push(20)
s.push(30)
s.push(40)
s.push(50)
print(s.pop())   
print(s.peek()) '''
