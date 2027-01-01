/**
 * Definition for singly-linked list.
 * class ListNode {
 *     constructor(val = 0, next = null) {
 *         this.val = val;
 *         this.next = next;
 *     }
 * }
 */

class Solution {
    /**
     * @param {ListNode} head
     * @return {ListNode}
     */
    reverseList(head: ListNode | null): ListNode | null {
    let formerNode = null
    while (head !== null) {
        const originalNextNode = head.next
        head.next = formerNode
        formerNode = head
        head = originalNextNode
    }
    return formerNode
}
}
