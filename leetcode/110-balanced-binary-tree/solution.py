from typing import Optional


class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        balanced = True

        # return height from node
        def dfs(node: Optional[TreeNode]) -> int:
            nonlocal balanced
            if not node or not balanced:
                return 0
            left_height = dfs(node.left)
            right_height = dfs(node.right)
            diff = abs(left_height - right_height)
            if diff >= 2:
                balanced = False
            return 1 + max(left_height, right_height)

        dfs(root)

        return balanced
