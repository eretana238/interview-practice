from typing import Optional


class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        # dfs keep track of max depth
        res = 0

        def dfs(root: Optional[TreeNode], depth: int) -> None:
            nonlocal res
            if not root:
                return
            res = max(res, depth)
            dfs(root.left, depth + 1)
            dfs(root.right, depth + 1)

        if not root:
            return 0
        dfs(root, 1)
        return res
