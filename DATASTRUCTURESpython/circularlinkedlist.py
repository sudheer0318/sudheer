class Node:
    def __init__(self,data):
        self.data=data
        self.next=None
class CLL:
    def __init__(self):
        self.head=None
        self.tail=None
    def display(self):
        if self.head is None:
            print('CLL is empty')
            return
        temp=self.head
        print(temp.data,end='-->')
        while temp.next!=self.head:
            temp=temp.next
            print(temp.data,end='-->')


    def astart(self,a):  # Adding an element at the starting of the CLL
        ne=Node(a)
        if self.head is None:
            ne.next=ne
            self.head=ne  
            return
        temp=self.head
        while temp.next!=self.head:
            temp=temp.next
        temp.next=ne
        ne.next=self.head
        self.head=ne


    def aend(self,a):
        ne=Node(a)      #Adding an element at the end of the CLL
        if self.head is None:
            ne.next=ne
            self.head=ne
            return
        temp=self.head
        while temp.next!=self.head:
            temp=temp.next
        temp.next=ne
        ne.next=self.head

    def dstart(self):            #deleting at the starting of the node in CLL
        if self.head is None:
            print('List is empty')
            return
        if self.head.next == self.head:
            self.head= None
            return
        last=self.head
        while last.next!=self.head:
            last=last.next
        self.head=self.head.next
        last.next=self.head

    def dend(self):            #deleting at the ending of the node in CLL
        if self.head is None:
            print('List is empty')
            return
        if self.head.next == self.head:
            self.head= None
            return
        temp=self.head
        prev=None
        while temp.next!=self.head:
            prev=temp
            temp=temp.next
        prev.next=self.head    

      

        
L=CLL()
n1=Node(10)
L.head=n1
L.tail=n1
L.tail.next=L.head
L.display()
print()

n2=Node(20)
L.tail.next=n2
L.tail=n2
L.tail.next=L.head
L.display()
print()   

n3=Node(30)
L.tail.next=n3
L.tail=n3
L.tail.next=L.head
L.display()
print()

L.astart(5)
L.display()
print()

L.aend(40)
L.display()
print()

L.dstart()
L.display()
print()


L.dend()
L.display()
print()