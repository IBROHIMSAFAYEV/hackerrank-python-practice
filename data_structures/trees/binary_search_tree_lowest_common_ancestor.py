# HackerRank: Binary Search Tree : Lowest Common Ancestor



# Enter your code here. Read input from STDIN. Print output to STDOUT
'''
class Node:
      def __init__(self,info): 
          self.info = info  
          self.left = None  
          self.right = None 
           

       // this is a node of the tree , which contains info as data, left , right
'''

def lca(root, v1, v2):
    lo, hi = min(v1, v2), max(v1, v2)
    while root:
        if hi < root.info:
            root = root.left
        elif lo > root.info:
            root = root.right
        else:
            return root

