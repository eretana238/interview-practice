# 94. Binary Tree Inorder Traversal

https://leetcode.com/problems/binary-tree-inorder-traversal/

Given the root of a binary tree, return the inorder traversal of its node values.

## Approach

DFS. Go left, record the node, go right.

Preorder, inorder, and postorder are this same walk. Only `answer.append` moves:

- preorder: append, then left, then right
- inorder: left, append, right
- postorder: left, right, append

## Complexity

- Time: O(n). Each node is recorded once.
- Space: O(h) for the call stack, plus O(n) for the answer list.

## Edge cases

- Empty tree: the walk returns immediately and the answer stays empty.
- Single node: both calls hit `None`, so the answer is that one value.
- Only left children, or only right children: the empty side returns at once, and values still come out in inorder.
