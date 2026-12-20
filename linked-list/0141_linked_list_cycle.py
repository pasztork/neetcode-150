class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def hasCycle(self, head: ListNode | None) -> bool:
        seen = set()
        while head:
            if head in seen:
                return True
            seen.add(head)
            head = head.next
        return False

    def hasCycle2(self, head: ListNode | None) -> bool:
        slow, fast = head, head
        while fast:
            slow, fast = slow.next, fast.next.next if fast.next else fast.next
            if slow and slow == fast:
                return True
        return False
