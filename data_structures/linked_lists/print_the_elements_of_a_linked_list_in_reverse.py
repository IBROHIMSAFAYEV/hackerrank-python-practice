# HackerRank: Print in Reverse



#
# Complete the 'reversePrint' function below.
#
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

def reversePrint(llist):
    vals = []
    while llist:
        vals.append(llist.data)
        llist = llist.next
    for v in reversed(vals):
        print(v)

