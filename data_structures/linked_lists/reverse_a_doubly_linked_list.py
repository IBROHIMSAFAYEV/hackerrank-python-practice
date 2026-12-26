# HackerRank: Reverse a doubly linked list



#
# Complete the 'reverse' function below.
#
# The function is expected to return an INTEGER_DOUBLY_LINKED_LIST.
# The function accepts INTEGER_DOUBLY_LINKED_LIST llist as parameter.
#

#
# For your reference:
#
# DoublyLinkedListNode:
#     int data
#     DoublyLinkedListNode next
#     DoublyLinkedListNode prev
#
#

def reverse(llist):
    head = None
    cur = llist
    while cur:
        cur.prev, cur.next = cur.next, cur.prev
        head = cur
        cur = cur.prev
    return head

