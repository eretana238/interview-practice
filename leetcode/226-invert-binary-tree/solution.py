from typing import Optional


class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        # dfs at root make swap of left and right
        if not root:
            return None

        def dfs(node: Optional[TreeNode]) -> None:
            if not node:
                return
            temp = node.left
            node.left = node.right
            node.right = temp
            dfs(node.left)
            dfs(node.right)

        dfs(root)
        return root
