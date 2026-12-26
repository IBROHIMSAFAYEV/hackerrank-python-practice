# HackerRank: Insert a node at a specific position in a linked list

#
# Complete the 'insertNodeAtPosition' function below.
#
# The function is expected to return an INTEGER_SINGLY_LINKED_LIST.
# The function accepts following parameters:
#  1. INTEGER_SINGLY_LINKED_LIST llist
#  2. INTEGER data
#  3. INTEGER position
#

#
# For your reference:
#
# SinglyLinkedListNode:
#     int data
#     SinglyLinkedListNode next
#
#

def insertNodeAtPosition(llist, data, position):
    node = SinglyLinkedListNode(data)
    if position == 0 or llist is None:
        node.next = llist
        return node
    cur = llist
    for _ in range(position-1):
        cur = cur.next
    node.next = cur.next
    cur.next = node
    return llist
