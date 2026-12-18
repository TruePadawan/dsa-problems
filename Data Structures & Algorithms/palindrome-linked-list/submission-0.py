# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def isPalindrome(self, head: Optional[ListNode]) -> bool:
        string = ""
        l = head
        while l is not None:
            string += str(l.val)
            l = l.next
        
        return string == string[::-1]