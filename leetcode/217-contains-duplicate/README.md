# 217. Contains Duplicate

https://leetcode.com/problems/contains-duplicate/

Return true if any value in `nums` appears at least twice.

## Approach

One pass with a set of values already seen. A value already in the set is a duplicate, so return true immediately. Otherwise add it. No hit after the full array means every value is unique.

A set matches the check: membership only, no stored count.

## Complexity

- Time: O(n)
- Space: O(n)

## Edge cases

- Empty or one element: the loop never hits, so return false.
- Duplicate as soon as a value repeats: return true and skip the rest.
- All unique: return false after the full pass.
