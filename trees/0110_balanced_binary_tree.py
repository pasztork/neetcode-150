from functools import cache
from common import TreeNode, create_binary_tree
from typing import Optional


class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        if not root:
            return True

        @cache
        def height(node: Optional[TreeNode]) -> int:
            if not node:
                return 0
            return 1 + max(height(node.left), height(node.right))

        return (abs(height(root.left) - height(root.right)) <= 1
                and self.isBalanced(root.left) and self.isBalanced(root.right))


s = Solution()
assert s.isBalanced(create_binary_tree([1, 2, 3, None, None, 4]))
assert not s.isBalanced(create_binary_tree([1, 2, 3, None, None, 4, None, 5]))
assert s.isBalanced(create_binary_tree([]))
assert not s.isBalanced(create_binary_tree(
    [1, 2, 2, 3, None, None, 3, 4, None, None, 4]))
