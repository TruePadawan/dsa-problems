# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def nodesBetweenCriticalPoints(self, head: Optional[ListNode]) -> List[int]:
        min_num, max_num = math.inf, -math.inf
        first_crit_idx = -1
        latest_crit_idx = -1
        idx = 0
        last_node = None
        while head is not None:
            if last_node is not None and head.next is not None:
                is_crit_point = self.is_critical_point(last_node, head)
                # We want to calc a min whenever we encounter more than one crit point
                if is_crit_point and latest_crit_idx != -1:
                    min_num = min(idx - latest_crit_idx, min_num)
                
                # We want to calc a max every time we have more than one crit point
                if is_crit_point and first_crit_idx != -1:
                    max_num = idx - first_crit_idx
                
                if is_crit_point:
                    latest_crit_idx = idx
                if is_crit_point and first_crit_idx == -1:
                    first_crit_idx = idx
            last_node = head
            head = head.next
            idx += 1
        
        if min_num == math.inf:
            min_num = -1
        if max_num == -math.inf:
            max_num = -1
        return [min_num, max_num]
    
    def is_critical_point(self, prev: ListNode, curr: ListNode) -> bool:
        left = prev.val
        mid = curr.val
        right = curr.next.val
        if mid > left and mid > right:
            return True
        if mid < left and mid < right:
            return True
        return False