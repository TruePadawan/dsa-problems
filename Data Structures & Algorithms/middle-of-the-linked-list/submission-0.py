# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def middleNode(self, head: Optional[ListNode]) -> Optional[ListNode]:
        l = head
        r = head
        length = 1
        
        while r.next != None:
            r = r.next
            length += 1
        
        mid = length // 2

        i = 0
        while i != mid:
            l = l.next
            i += 1
        
        return l