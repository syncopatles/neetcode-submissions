# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        # have a pointer pointing at the tail of our solution
        # algorithm that on each loop reads both pointers, chooses the one that
        # is lower, points the tail.next of solution to the new pointer, 
        # and advances the chosen pointer down 1 in the LL

        tail = ListNode()
        head = tail

        while (list1 != None or list2 != None):
            if list1 == None:
                tail.next = list2
                list2 = list2.next
            elif list2 == None:
                tail.next = list1
                list1 = list1.next
            elif list1.val < list2.val:
                # set tail equal to list1
                tail.next = list1
                list1 = list1.next
            else:
                tail.next = list2
                list2 = list2.next
            tail = tail.next
        return head.next

        