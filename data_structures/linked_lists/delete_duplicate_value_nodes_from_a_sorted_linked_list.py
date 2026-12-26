# HackerRank: Delete duplicate-value nodes from a sorted linked list



#
# Complete the 'removeDuplicates' function below.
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

def removeDuplicates(llist):
    cur = llist
    while cur and cur.next:
        if cur.next.data == cur.data:
            cur.next = cur.next.next
        else:
            cur = cur.next
    return llist

