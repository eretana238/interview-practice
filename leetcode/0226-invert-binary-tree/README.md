# 226. Invert Binary Tree

https://leetcode.com/problems/invert-binary-tree/

Given the root of a binary tree, invert it and return the root. Every left child becomes the right child and the other way around, through the whole tree.

## Approach

DFS from the root. At each node, swap `left` and `right`, then invert both children the same way. An empty node returns immediately.

Swap before the recursive calls. The child pointers are already exchanged when the calls go down, and each subtree inverts itself.

`iterative.py` does the same swap with a `deque`. `popleft` takes from the left, so the walk is level order. Every node is still swapped once, so the tree matches the recursive version.

## Complexity

- Time: O(n). Each node is swapped once.
- Space: O(h) for the recursive call stack. The iterative deque holds one level and is O(n) on the widest level.

## Edge cases

- Empty tree: return `None`.
- Single node: the swap exchanges two empty children, so the node is unchanged.
- Missing child: `None` moves to the other side. The real child is still inverted.
- Skewed tree: still one swap per node. Recursion depth is n. The level-order queue stays one node wide on a chain, and holds the widest level on a full tree.
