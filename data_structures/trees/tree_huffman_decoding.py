# HackerRank: Tree: Huffman Decoding



"""class Node:
    def __init__(self, freq,data):
        self.freq= freq
        self.data=data
        self.left = None
        self.right = None
"""        

# Enter your code here. Read input from STDIN. Print output to STDOUT
def decodeHuff(root, s):
    if root.left is None and root.right is None:
        print(root.data * len(s))
        return
    out = []
    node = root
    for ch in s:
        node = node.left if ch == "0" else node.right
        if node.left is None and node.right is None:
            out.append(node.data)
            node = root
    print("".join(out))

