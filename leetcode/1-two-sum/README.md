# 1. Two Sum

https://leetcode.com/problems/two-sum/

Return the indices of the two numbers in `nums` that add up to `target`. Each input has exactly one solution. Do not use the same index twice. Order of the two indices does not matter.

## Approach

One pass with a map from value to index. For each number, the partner is `target - num`. If that partner is already in the map, return its index and the current index. Otherwise store the current number.

The map fills as you walk, so a value is only a partner for a later index. Both indices stay distinct even when the two values are equal.

## Complexity

- Time: O(n)
- Space: O(n)

## Edge cases

- Pair is the first two elements: the second finds the first already stored.
- Same value twice (`[3, 3]`, target `6`): the check runs before the store, so the second 3 finds the first index.
- Partner sits later in the array: the earlier value waits in the map until the later one arrives.
- Negatives and zero: `target - num` still names the partner. The map does not care about sign.
