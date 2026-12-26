class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def create_linked_list(lst: list[int]) -> ListNode | None:
    if not lst: return None
    current = head = ListNode(lst[0])
    for i in range(1, len(lst)):
        current.next = ListNode(lst[i])
        current = current.next
    return head


def are_equal(l1: ListNode, l2: ListNode) -> bool:
    while l1 and l2:
        if l1.val != l2.val: return False
        l1, l2 = l1.next, l2.next
    return not l1 and not l2


def print_list(head: ListNode) -> None:
    while head:
        print(head.val, end=' ')
        head = head.next
    print()
