# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        nn = head
        prev = None
        while nn:
            nn.next , prev,nn = prev,nn,nn.next

        return prev