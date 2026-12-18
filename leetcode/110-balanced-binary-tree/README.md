# 110. Balanced Binary Tree

https://leetcode.com/problems/balanced-binary-tree/

Given the root of a binary tree, return `true` if it is height-balanced. A height-balanced tree has every node's left and right subtrees differing in height by at most 1.

## Approach

One post-order DFS that returns subtree height. At each node, compare the left and right heights returned by its children. If `abs(left_height - right_height) >= 2`, mark the tree unbalanced.

Once `balanced` is `False`, the DFS short-circuits by returning 0 on the remaining calls. The final answer comes from the flag, not from returning a sentinel height like `-1`.

## Complexity

- Time: O(n). Each node is visited once before any short-circuit.
- Space: O(h) for the call stack.

## Edge cases

- Empty tree: `dfs` returns 0, stays balanced.
- Single node: both heights are 0, stays balanced.
- Skewed tree: imbalance is found near the bottom, `balanced` flips to `False`.
- Imbalance below the root: checked at the exact node where it occurs, not just at the root.
