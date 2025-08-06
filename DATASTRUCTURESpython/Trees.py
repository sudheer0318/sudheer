#A tree is a non linear data structure 
# It contasins a root node and having edges, siblings....
class Node:
    def __init__(self,data):
        self.data=data
        self.left=None
        self.right=None
    def display(self) :
        if self.left:
            self.left.display()
        print(self.data,end=' ')
        if self.right:
            self.right.display()
        #print(self.data,end=' ')6
    '''def preorder(node):
       print(node.data,end=' ')
       if node.left:
          node.left.display()
       if node.right:
          node.right.display()   '''
def preorder(node):
    if node:
        print(node.data,end=' ') 
        preorder(node.left)
        preorder(node.right)

    '''def postorder(node):
        if node.left:
            node.left.display()
        if node.right:
            node.right.display() 
        print(node.data,end=' ') '''
def postorder(node): 
    if node:
        postorder(node.left)
        postorder(node.right)
        print(node.data,end=' ')  

    '''def levelorder(): '''    
                
t=Node(1)  
t.left=Node(20)
t.right=Node(30)
t.left.right=Node(3) 
t.left.left=Node(4) 
t.right.left=Node('A')
t.right.right=Node('B') 
t.display() 
print('--->inorder')
preorder(t)
print("---> preorder")
postorder(t)
print('-->postorder')





#.......Dictionay
'''s=input()
d={}
for i in s:
    d[i]=s.count(i)
print(d)'''
8
