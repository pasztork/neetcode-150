class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def reverseList(self, head: ListNode | None) -> ListNode | None:
        nxt, prev = head, None
        while nxt:
            head = nxt
            nxt = head.next
            head.next = prev
            prev = head
        return head
