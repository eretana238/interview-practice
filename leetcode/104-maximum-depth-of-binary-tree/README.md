# 104. Maximum Depth of Binary Tree

https://leetcode.com/problems/maximum-depth-of-binary-tree/

Given the root of a binary tree, return its maximum depth. Depth is the number of nodes on the longest root-to-leaf path.

## Approach

Height of a node is one plus the taller child. An empty child has height 0, so a leaf is 1.

`dfs.py` is the same walk with an explicit depth argument. It stores the running max in `res` instead of returning the height.

`bfs.py` counts levels. Each loop peels one level with `popleft`, then adds 1.

`stack.py` is that DFS on an explicit stack of `(node, depth)`.

## Complexity

- Time: O(n). Each version visits every node once.
- Space: O(h) for the recursive calls and for the explicit stack. The level-order deque is O(n) on the widest level.

## Edge cases

- Empty tree: 0.
- Single node: 1.
- Skewed tree: depth is n. Recursion and the explicit stack grow with the chain. The queue stays one node wide.
- Full tree: the queue holds the bottom level.
