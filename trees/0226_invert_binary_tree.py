class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def invertTree(self, root: TreeNode | None) -> TreeNode | None:
        if not root: return None
        return TreeNode(val=root.val, left=self.invertTree(root.right), right=self.invertTree(root.left))
