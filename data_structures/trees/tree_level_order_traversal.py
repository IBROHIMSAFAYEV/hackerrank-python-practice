# HackerRank: Tree: Level Order Traversal



"""
Node is defined as
self.left (the left child of the node)
self.right (the right child of the node)
self.info (the value of the node)
"""
def levelOrder(root):
    queue = [root] if root else []
    for node in queue:
        if node.left:
            queue.append(node.left)
        if node.right:
            queue.append(node.right)
    print(*[node.info for node in queue])

