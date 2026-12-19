# 100. Same Tree

https://leetcode.com/problems/same-tree/

Given the roots of two binary trees, return `true` if they have the same structure and the same values at every corresponding node.

## Approach

Compare corresponding nodes recursively. If either node is `None`, the pair matches only when both are `None`. Otherwise, compare their values and check both pairs of children. Stop at the first mismatch.

## Complexity

- Time: O(n) in the worst case, where n is the size of the smaller tree.
- Space: O(h) for the recursion stack, where h is the height of the shorter tree.

## Edge cases

- Both trees are empty: return `true`.
- Only one tree is empty: return `false`.
- Matching values with different structures: return `false` when a child is missing on one side.
