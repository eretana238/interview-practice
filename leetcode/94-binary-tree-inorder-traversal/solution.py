from typing import List, Optional


class Solution:
    def inorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
        answer = []

        def dfs(root: Optional[TreeNode]) -> None:
            if not root:
                return
            # inorder. append before both calls = preorder; after both = postorder
            dfs(root.left)
            answer.append(root.val)
            dfs(root.right)

        dfs(root)
        return answer
