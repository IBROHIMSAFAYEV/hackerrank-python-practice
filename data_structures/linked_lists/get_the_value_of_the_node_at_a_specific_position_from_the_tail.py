# HackerRank: Get Node Value



#
# Complete the 'getNode' function below.
#
# The function is expected to return an INTEGER.
# The function accepts following parameters:
#  1. INTEGER_SINGLY_LINKED_LIST llist
#  2. INTEGER positionFromTail
#

#
# For your reference:
#
# SinglyLinkedListNode:
#     int data
#     SinglyLinkedListNode next
#
#

def getNode(llist, positionFromTail):
    lead = llist
    for _ in range(positionFromTail):
        lead = lead.next
    trail = llist
    while lead.next:
        lead = lead.next
        trail = trail.next
    return trail.data

