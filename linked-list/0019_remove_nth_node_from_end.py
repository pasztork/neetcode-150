from common import ListNode, are_equal, create_linked_list
from typing import Optional


class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        slow, fast = head, head
        for _ in range(n):
            fast = fast.next

        if not fast:
            return head.next

        while fast.next:
            slow = slow.next
            fast = fast.next

        slow.next = slow.next.next
        return head


s = Solution()
assert are_equal(s.removeNthFromEnd(create_linked_list(
    [1, 2, 3, 4]), 2), create_linked_list([1, 2, 4]))
assert are_equal(s.removeNthFromEnd(
    create_linked_list([5]), 1), create_linked_list([]))
assert are_equal(s.removeNthFromEnd(
    create_linked_list([1, 2]), 2), create_linked_list([2]))
assert are_equal(s.removeNthFromEnd(
    create_linked_list([1, 2, 3, 4, 5]), 2), create_linked_list([1, 2, 3, 5]))
