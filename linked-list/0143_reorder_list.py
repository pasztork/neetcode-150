from common import ListNode, are_equal, create_linked_list
from typing import Optional


class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        # find middle
        slow, fast = head, head.next
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

        # reverse second half
        second = slow.next
        prev = slow.next = None
        while second:
            tmp = second.next
            second.next = prev
            prev = second
            second = tmp

        # merge
        first, second = head, prev
        while second:
            tmp1, tmp2 = first.next, second.next
            first.next = second
            second.next = tmp1
            first, second = tmp1, tmp2


s = Solution()
head = create_linked_list([2, 4, 6, 8])
s.reorderList(head)
assert are_equal(head, create_linked_list([2, 8, 4, 6]))
head = create_linked_list([2, 4, 6, 8, 10])
s.reorderList(head)
assert are_equal(head, create_linked_list([2, 10, 4, 8, 6]))
