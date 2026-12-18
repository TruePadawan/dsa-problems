# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def isPalindrome(self, head: Optional[ListNode]) -> bool:
        slow = head
        fast = head
        while fast is not None and fast.next is not None:
            slow = slow.next
            fast = fast.next.next
        # Slow is at the middle

        # reverse second half
        mid = slow
        former_node = None
        while mid is not None:
            original_next_node = mid.next
            mid.next = former_node
            former_node = mid
            mid = original_next_node
        
        first = head
        second = former_node

        while first is not None and second is not None:
            if first.val != second.val:
                return False
            first = first.next
            second = second.next
        
        return True


    