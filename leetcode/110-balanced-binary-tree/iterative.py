class Solution:
    def isBalanced(self, root: TreeNode | None) -> bool:
        if not root:
            return True
        stack = [(root, False)]
        heights = dict()
        while stack:
            node, visited = stack.pop()
            if not visited:
                stack.append((node, True))
                if node.right: stack.append((node.right, False))
                if node.left: stack.append((node.left, False))
            else:
                left_height = heights.get(node.left,0)
                right_height = heights.get(node.right,0)
                if abs(left_height - right_height) >= 2:
                    return False

                heights[node] = 1 + max(left_height, right_height)

        return True
