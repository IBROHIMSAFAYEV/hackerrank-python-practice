# HackerRank: Compare two linked lists



# Complete the compare_lists function below.

#
# For your reference:
#
# SinglyLinkedListNode:
#     int data
#     SinglyLinkedListNode next
#
#
def compare_lists(llist1, llist2):
    a, b = llist1, llist2
    while a and b:
        if a.data != b.data:
            return 0
        a = a.next
        b = b.next
    return 1 if a is None and b is None else 0

