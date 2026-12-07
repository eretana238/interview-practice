# 2. Add Two Numbers

https://leetcode.com/problems/add-two-numbers/

Two non-empty lists store non-negative integers, one digit per node, least significant digit first. Add them and return the sum in the same order. No leading zeros except the number 0 itself.

## Approach

One pass, digit by digit, already in least-significant-digit order. A dummy head makes the first real digit `head.next`, so the loop never special-cases an empty result.

Each step reads `l1.val` and `l2.val`, or 0 when that list is exhausted. `op` is those digits plus `carry`. The node stored is `op % 10`. The next carry is 1 when `op >= 10`, otherwise 0. Advance whichever list still has a node.

The loop condition is `l1 or l2 or carry`. The carry term is the extra digit when the highest column overflows.

Return `head.next`. The dummy is not part of the sum.

## Complexity

- Time: O(max(n, m)). One step per digit of the longer list, plus one more when a final carry remains.
- Space: O(max(n, m)) for the output list. The carry and the dummy are O(1) besides that.

## Edge cases

- Different lengths: the finished list contributes 0, so leftover digits of the longer list still add with the carry.
- Final carry (`[9,9]` + `[1]`): both lists end with `carry` still 1, so the loop appends a `[1]`. Result is `[0,0,1]`.
- Both zero: one step, `op` is 0, carry stays 0, result is `[0]`.
- One list is a single 0 (`[1,8]` + `[0]`): the 0 adds nothing and the other digits pass through.

## Brute force

`brute.py` reverses both lists, concatenates the digits into integers, adds those, and rebuilds the list from the decimal string. Python integers do not overflow. Each `+=` copies the growing string, so the build is quadratic. The reverses rewrite `l1` and `l2`.

- Time: O((n + m)²)
- Space: O(n + m)
