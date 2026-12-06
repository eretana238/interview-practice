# 19. Remove Nth Node From End of List

https://leetcode.com/problems/remove-nth-node-from-end-of-list/

Given the head of a singly linked list, remove the nth node from the end and return the head. `n` is always valid: `1 <= n <=` length.

## Approach

Two pointers with a fixed gap of `n`. Walk `curr` `n` steps from `head`. If that walk falls off the list, the head is the node to remove, so return `head.next`.

Otherwise `curr` sits `n` nodes ahead of `prev`, which starts at `head`. Move both forward until `curr` is the last node. The gap never changes, so `prev.next` is the nth from the end. Unlink it with `prev.next = prev.next.next`.

One traversal. No length count and no dummy node. The early return covers the case a dummy would handle: deleting the head when nothing sits in front of it.

## Complexity

- Time: O(L), where L is the number of nodes. The first walk is `n` steps and the second is `L - n` steps.
- Space: O(1)

## Edge cases

- Single node (`n = 1`): the first walk sets `curr` to `None`, so return `None`.
- Remove the head (`n` equals the length): same early return, `head.next`.
- Remove the tail (`n = 1`): the second loop stops with `prev` on the node before the tail, and `prev.next` becomes `None`.
- Remove a middle node: `prev` lands on the predecessor, and the skip drops exactly one node.

## Brute force

`brute.py` stores every node, then indexes from the end. `nodes[-n]` is the node to remove, so `nodes[-n-1]` is the predecessor. Set that predecessor's `next` to skip one node.

When `n` equals the length, `-n-1` is past the start of the list, and the node to remove is the head. Return `head.next` before the index.

- Time: O(L)
- Space: O(L) for the node list
