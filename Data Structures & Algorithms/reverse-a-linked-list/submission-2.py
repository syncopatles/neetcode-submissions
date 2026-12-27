# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        # base case: when we have no head.next
        # subproblem: save curr.next as ORIGINAL_NEXT, point curr.next at previous, then move on to ORIGINAL_NEXT node 

        if not head or not head.next:
            return head;

        newHead = self.reverseList(head.next)

        head.next.next = head

        head.next = None

        return newHead
        