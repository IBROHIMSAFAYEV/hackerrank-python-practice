# HackerRank: Reverse a linked list



#
# Complete the 'reverse' function below.
#
# The function is expected to return an INTEGER_SINGLY_LINKED_LIST.
# The function accepts INTEGER_SINGLY_LINKED_LIST llist as parameter.
#

#
# For your reference:
#
# SinglyLinkedListNode:
#     int data
#     SinglyLinkedListNode next
#
#

def reverse(llist):
    prev = None
    while llist:
        nxt = llist.next
        llist.next = prev
        prev = llist
        llist = nxt
    return prev

