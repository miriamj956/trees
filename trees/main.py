class Node():
    def __init__(self, a):
        self.value = a
        self.right = None
        self.left = None

#preorder traversal (root - left - right)
def preorder(root):
    print(root.value, end = " ")
    if root.left != None:
        preorder(root.left)
    if root.right != None:
        preorder(root.right)

# Inorder traversal (Left - root - right)
def Inorder(root):
    if root.left != None:
        Inorder(root.left)
    print(root.value, end = " ")
    if root.right != None:
        Inorder(root.right)

# post order traveral (left - right - root)
def postorder(root):
    if root.left != None:
        postorder(root.left)
    if root.right != None:
        postorder(root.right)
    print(root.value, end = " ")    

root = Node(9)
root.left = Node(15)
root.right = Node(12)
root.left.left = Node(5)
root.left.right = Node(2)
root.right.right = Node(20)
root.right.left = Node(19)
root.left.left.right = Node(17)
root.right.left.right = Node(38)

preorder(root)
print()
Inorder(root)
print()
postorder(root)