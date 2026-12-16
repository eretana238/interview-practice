# 543. Diameter of Binary Tree

https://leetcode.com/problems/diameter-of-binary-tree/

Given the root, return the diameter: the longest path between any two nodes, counted in edges. The path does not have to pass through the root.

## Approach

One DFS. At each node, the longest path through that node is the left height plus the right height. Track the best of those in `res`.

The function returns height: 0 for an empty node, otherwise `1 + max(left, right)`. A leaf returns 1, so the path through a parent of two leaves is 2 edges.

The best path can sit below the root. `res` updates on the way back, at the node where both sides are long, before the root only sees the taller height.

## Complexity

- Time: O(n). Each node is visited once.
- Space: O(h) for the call stack.

## Edge cases

- Empty tree: `dfs` returns 0 and `res` stays 0.
- Single node: both heights are 0, so the diameter is 0.
- Skewed tree: one side is always 0, and the best sum is the chain length in edges.
- Best path below the root: `res` is updated at that node. The root's return value is only a height, not the diameter.
