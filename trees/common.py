from collections import deque


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def create_binary_tree(lst: list[int | None]) -> TreeNode | None:
    if not lst:
        return None
    root = TreeNode(lst.pop(0))
    q = deque([root])
    while q:
        n = q.popleft()
        val = lst.pop(0) if lst else None
        if val:
            n.left = TreeNode(val)
            q.append(n.left)
        val = lst.pop(0) if lst else None
        if val:
            n.right = TreeNode(val)
            q.append(n.right)
    return root


def print_binary_tree(root: TreeNode) -> None:
    q = deque([root])
    while q:
        n = q.popleft()
        print(n.val)
        if n.left:
            q.append(n.left)
        if n.right:
            q.append(n.right)
