# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        # we iterate through ll once with two pointers. 
        # for each node we set cur.next to prev
        # and we set the initial node's .next to 0

        prev = None

        cur = head

        while (cur):
            # save current node.next in temp variable
            temp = cur.next
            # point current node.next to previous node
            cur.next = prev
            # move previous to current (taking pointer along with us)
            prev = cur
            # advance to prior next node (temp)
            cur = temp
        return prev
        