# HackerRank: Binary Search Tree : Insertion
#
# Only the `insert` method below is the submitted solution; the Node class
# and the Solution class shell are HackerRank's own template for this
# problem (identical for every solver), added here just so the file is
# valid standalone Python.


class Node:
    def __init__(self, info):
        self.info = info
        self.left = None
        self.right = None
        self.level = None

    def __str__(self):
        return str(self.info)


class Solution:
    def __init__(self):
        self.root = None

    #Node is defined as
    #self.left (the left child of the node)
    #self.right (the right child of the node)
    #self.info (the value of the node)

    def insert(self, val):
        new = Node(val)
        if self.root is None:
            self.root = new
            return
        cur = self.root
        while True:
            if val < cur.info:
                if cur.left is None:
                    cur.left = new
                    return
                cur = cur.left
            else:
                if cur.right is None:
                    cur.right = new
                    return
                cur = cur.right
