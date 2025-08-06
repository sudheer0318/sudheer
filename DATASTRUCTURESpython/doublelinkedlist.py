class Node:
    def __init__(self,data):
        self.prev=None
        self.data=data
        self.next=None
class DLL:
    def __init__(self):          #Creation of the double linked list
        self.head=None 
    def display(self):
        if self.head is None:
            print('List is empty') 
            return
        temp=self.head
        while temp:
            print(temp.data,end='<-->')
            temp=temp.next
        print('None')

    def aend(self,a):
        ne=Node(a)                    # Adding element at the end of the DLL
        if self.head is None:
            self.head=ne
            return
        temp=self.head
        while temp.next:
            temp=temp.next
        temp.next=ne
        ne.prev=temp

    def astart(self,a):      # Adding a new node at the starting of the DLL 
        ne=Node(a)
        if self.head is None:
            self.head=ne
            return
        ne.next=self.head
        self.head.prev=ne
        self.head=ne

    def atp(self,pos,a):         #Adding new node at any position
        ne=Node(a)
        if pos==0:
            ne.next=self.head
            self.head.prev=ne
            self.head=ne      #calling from the adding the node at the starting of the DLL
            return
        temp=self.head
        for i in range(pos-1):
            if temp is None:                                            
                print('POS out of range')
                return
            temp=temp.next
        ne.next=temp.next
        if temp.next:
            temp.next.prev=ne
        temp.next=ne
        ne.prev=temp    

        
L=DLL()
n1=Node(10)
L.head=n1  
n2=Node(20)
n1.next=n2
n2.prev=n1 
n3=Node(30)
n2.next=n3 
n3.prev=n2
n4=Node(40)
n3.next=n4
n4.prev=n3
print()
L.display()
L.aend(50)
print()
L.display()
L.astart(60)
print()
L.display()
print()
L.atp(3,80)
L.display()
print()


#Take a number 25 convert to binary 11001 replace 0's with 1 and 1's with 0's and convert it to the decimal
