class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def mergeTwoLists(self, list1: ListNode | None, list2: ListNode | None) -> ListNode | None:
        if not list1 and not list2:
            return None
        head, lst = None, None
        while list1 or list2:
            if not lst:
                lst = ListNode()
                head = lst
            else:
                lst.next = ListNode()
                lst = lst.next
            if not list1:
                val = list2.val
                list2 = list2.next
            elif not list2:
                val = list1.val
                list1 = list1.next
            elif list1.val < list2.val:
                val = list1.val
                list1 = list1.next
            else:
                val = list2.val
                list2 = list2.next
            lst.val = val
        return head
