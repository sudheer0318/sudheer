class Node:
    def __init__(self,data):
        self.data=data
        self.right=None
        self.left=None
    def display(self):
        if self.left:
            self.left.display()
        print(self.data,end=' ')
        if self.right:
            self.right.display()        
    def BST(self,data):   #data=10
        if self.data<data:     # 9<10
            if self.right is None:
                self.right=Node(data)
            else:
                self.right.BST(data)
        else:
            if self.left is None:
                self.left=Node(data)  
            else:
                self.left.BST(data)  
    def max(root):
          curr=root
          while curr.right:
              curr=curr.right
          return curr.data  
    def find(self,key):
        crr=self 
        while crr:
            if crr.data==key:
                return True
            elif key<crr.data:
                crr=crr.left
            else:  
                crr=crr.right     
#..................................................
a=[10,2,7,13,4,18,11,8,1]
root=Node(9)
for i in a:
    root.BST(i)
root.display()
print()
print(root.max())
