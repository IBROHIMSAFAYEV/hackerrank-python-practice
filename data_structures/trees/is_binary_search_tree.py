# HackerRank: Is This a Binary Search Tree?



""" Node is defined as
class node:
  def __init__(self, data):
      self.data = data
      self.left = None
      self.right = None
"""
def check_binary_search_tree_(root):
    stack = [(root, float("-inf"), float("inf"))]
    while stack:
        node, lo, hi = stack.pop()
        if node is None:
            continue
        if not lo < node.data < hi:
            return False
        stack.append((node.left, lo, node.data))
        stack.append((node.right, node.data, hi))
    return True

