# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        # edge case
        if not head:
            return None
        # Base case
        if not head.next:
            return head
        # Recursion
        h = self.reverseList(head.next)
        # work we need to do
        head.next.next = head
        head.next = None
        return h
        
        