# HackerRank: Find Merge Point of Two Lists



# Complete the findMergeNode function below.

#
# For your reference:
#
# SinglyLinkedListNode:
#     int data
#     SinglyLinkedListNode next
#
#
def findMergeNode(head1, head2):
    a, b = head1, head2
    while a is not b:
        a = a.next if a else head2
        b = b.next if b else head1
    return a.data

