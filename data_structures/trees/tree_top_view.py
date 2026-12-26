# HackerRank: Tree : Top View



"""
Node is defined as
self.left (the left child of the node)
self.right (the right child of the node)
self.info (the value of the node)
"""
def topView(root):
    seen = {}
    queue = [(root, 0)] if root else []
    for node, d in queue:
        if d not in seen:
            seen[d] = node.info
        if node.left:
            queue.append((node.left, d - 1))
        if node.right:
            queue.append((node.right, d + 1))
    print(*[seen[d] for d in sorted(seen)])

