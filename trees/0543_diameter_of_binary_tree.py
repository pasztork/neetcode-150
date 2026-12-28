from common import TreeNode, create_binary_tree
from typing import Optional


class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        stack = [root]
        m = {None: (0, 0)}
        while stack:
            node = stack[-1]
            if node.left and node.left not in m:
                stack.append(node.left)
            elif node.right and node.right not in m:
                stack.append(node.right)
            else:
                node = stack.pop()
                left_height, left_diameter = m[node.left]
                right_height, right_diameter = m[node.right]
                m[node] = (1 + max(left_height, right_height),
                            max(left_height + right_height, left_diameter, right_diameter))
        return m[root][1]


s = Solution()
assert s.diameterOfBinaryTree(create_binary_tree([1, None, 2, 3, 4, 5])) == 3
assert s.diameterOfBinaryTree(create_binary_tree([1, 2, 3])) == 2
