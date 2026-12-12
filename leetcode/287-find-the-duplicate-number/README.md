# 287. Find the Duplicate Number

https://leetcode.com/problems/find-the-duplicate-number/

`nums` has `n + 1` integers, each in `[1, n]`. Exactly one value is repeated. It may appear more than twice. Return that value. Do not modify `nums`. Use constant extra space.

## Approach

Treat each index as a node and `nums[i]` as its only outgoing edge. Values stay in `[1, n]` and index `0` is never a value, so `0` sits outside the cycle. The repeated value is the only node with more than one incoming edge, so the path from `0` enters exactly one cycle, and the entrance is the duplicate.

Floyd's cycle finding. `slow` moves one edge, `fast` moves two, until they meet inside the cycle. Then a second pointer starts at `0`. Advance it and `slow` one edge at a time. They meet at the cycle entrance. That value is the duplicate.

A set would find it in one pass, but the set is O(n) extra memory. The follow-up asks for linear time and constant space, which this walk satisfies without writing to the array.

## Complexity

- Time: O(n). The first walk meets inside the cycle, and the second walk is at most the path into the cycle.
- Space: O(1). Three integer pointers.

## Edge cases

- Two elements, `[1, 1]`: both pointers step to `1` immediately, then the second walk meets there.
- Duplicate appears more than twice, `[3, 3, 3, 3, 3]`: still one entrance (`3`). Extra edges into it do not add a second cycle.
- Duplicate is `n`, or the repeated pair sits at the end (`[1, 3, 4, 2, 2]`): the entrance is `2`, and the second walk returns it even though the first meeting was later in the cycle (`4`).
- First meeting is already the entrance: the second walk still steps both pointers once before comparing, and they land on that same value.
