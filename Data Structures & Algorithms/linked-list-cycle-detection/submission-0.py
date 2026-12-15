# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        # create a set
        # populate set with each index as iterate through LL
        # check set during each iteration if index already exists in set
        # if so return true
        # if index = -1 return false

        s = set()

        cur = head

        while cur:
            if cur in s:
                return True
            s.add(cur)
            cur = cur.next
        return False
            
            


        