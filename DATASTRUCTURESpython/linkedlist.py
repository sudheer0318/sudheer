#We can easily modify the organised data
# Two types
# 1. Linear data structure  (arrays,linked list,stack,queue)
# 2.Non-linear  (Trees, graphs)
# LINKED LIST TYPES
# single, double, circular-(single circular,double circular)


'''class Node:
    def __init__(self,data):
        self.data=data
        self.next=None
        #print(self.data,self.next) to check nodes are created or not
class SLL:                     # Single Linked List
    def __init__(self):
        self.head=None
    def display(self):
        if self.head is None:
            print('SLL is empty') 
        else:
            temp=self.head
            while temp:
                print(temp.data,end='')
                temp=temp.next     

n1=Node(100)    
n2=Node(200)
n3=Node(300)  
n4=Node(400)
L=SLL()
L.head=n1
n1.next=n2
n2.next=n3
n3.next=n4
L.display() '''





# adding at the end
'''class Node:
    def __init__(self,data):
        self.data=data
        self.next=None
        #print(self.data,self.next) to check nodes are created or not
class SLL:                     # Single Linked List
    def __init__(self):
        self.head=None
    def display(self):
        if self.head is None:
            print('SLL is empty') 
        else:
            temp=self.head
            while temp:
                print(temp.data,end='-->')
                temp=temp.next 
    def aend(self,a):                        #adding starts here for the above program
        ne=Node(a)
        temp=self.head
        while temp.next:
            temp=temp.next
        temp.next=ne                               ##########ends here
         
n1=Node(100)    
n2=Node(200)
n3=Node(300)  
n4=Node(400)
L=SLL()
L.head=n1
n1.next=n2
n2.next=n3
n3.next=n4
L.display() 
L.aend(1000)                      #added element
print()
L.display()'''


#Adding element to HEAD
'''class Node:
    def __init__(self,data):
        self.data=data
        self.next=None
        #print(self.data,self.next) to check nodes are created or not
class SLL:                     # Single Linked List
    def __init__(self):
        self.head=None
    def display(self):
        if self.head is None:
            print('SLL is empty') 
        else:
            temp=self.head
            while temp:
                print(temp.data,end='-->')
                temp=temp.next 
    def aend(self,a):                        #adding starts here for the above program
        ne=Node(a)
        temp=self.head                      #adding at end
        while temp.next:
            temp=temp.next
        temp.next=ne                               ##########ends here Above program


    def  astart(self,a):          #adding at the beginning
        ns=Node(a)
        if self.head is None:
            self.head=ns
        ns.next=self.head
        self.head=ns


    def atp(self,pos,a):            ##Adding new node at any position
        np=Node(a)
        if pos==0:
            np.next=self.head
            self.head=np
            return
        temp=self.head
        count=0
        while temp is not None and count<pos-1:
            temp=temp.next
            count=count+1
        if temp is None:
            print('Invalid position')
        else:
            np.next=temp.next
            temp.next=np  


n1=Node(100)    
n2=Node(200)
n3=Node(300)  
n4=Node(400)
L=SLL()
L.head=n1
n1.next=n2
n2.next=n3
n3.next=n4
L.display()

L.aend(1000)                      #added element
print()
L.display()

L.astart(2000)
print()
L.display()

L.atp(3,4000)
print()
L.display()'''



'''#deletion at the begining, ending, at any point

class Node:
    def __init__(self,data):
        self.data=data
        self.next=None
        #print(self.data,self.next) to check nodes are created or not
class SLL:                     # Single Linked List
    def __init__(self):
        self.head=None
    def display(self):
        if self.head is None:
            print('SLL is empty') 
        else:
            temp=self.head
            while temp:
                print(temp.data,end='-->')
                temp=temp.next  


    def dstart(self):               # Deletion at begining of the node
        if self.head is None:
            print("List is empty")
        else:
            self.head=self.head.next  


    def dend(self):                     #Deletion at the end
        if self.head is None:
            print("list is empty")
        elif self.head.next is None:
            self.head=None
        else:
            temp=self.head
            while temp.next:
                temp=temp.next
                temp.next=None

n1=Node(100)    
n2=Node(200)
n3=Node(300)  
n4=Node(400)
L=SLL()
L.head=n1
n1.next=n2
n2.next=n3
n3.next=n4
L.display()

L.dstart()
print()
L.display()

L.dend()
print()
L.display()'''


# Print the maximum element in the given linked list

class Node:
    def __init__(self,data):
        self.data=data
        self.next=None
        #print(self.data,self.next) to check nodes are created or not
class SLL:                     # Single Linked List
    def __init__(self):
        self.head=None
    def display(self):
        if self.head is None:
            print('SLL is empty') 
        else:
            temp=self.head
            while temp:
                print(temp.data,end='-->')
                temp=temp.next     
    def max(self):
        if self.head is None:
            print('List is empty')   
            return 
        max=self.head

n1=Node(100)    
n2=Node(200)
n3=Node(300)  
n4=Node(400)
L=SLL()
L.head=n1
n1.next=n2
n2.next=n3
n3.next=n4
L.display()



