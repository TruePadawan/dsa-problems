# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        self.carry = 0
        self.ans_node = None
        self.root = None
        self.recursive(l1, l2)
        if self.carry > 0:
            self.ans_node.next = ListNode(self.carry)
        return self.root
    
    def recursive(self, left: Optional[ListNode], right: Optional[ListNode]):
        if left is None and right is None:
            return
        
        l_val = 0 if left is None else left.val
        r_val = 0 if right is None else right.val
        ans = l_val + r_val + self.carry
        
        if ans >= 10:
            ans -= 10
            self.carry = 1
        else:
            self.carry = 0
        
        node = ListNode(ans)
        if self.ans_node is None:
            self.ans_node = node
            self.root = node
        else:
            self.ans_node.next = node
            self.ans_node = self.ans_node.next
        
        l = left.next if left is not None else None
        r = right.next if right is not None else None
        
        self.recursive(l, r)