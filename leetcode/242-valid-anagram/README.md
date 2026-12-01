# 242. Valid Anagram

https://leetcode.com/problems/valid-anagram/

Return true if `t` is an anagram of `s`. Same letters, same counts. Order does not matter.

## Approach

Different lengths cannot be an anagram, so return false before any counting. Count every character in `s`. Walk `t` and subtract. A character whose count is already 0 fails immediately. That covers a letter never in `s` and a letter used once too often.

No third loop. Counts start at `len(s)`. Each accepted character in `t` subtracts 1, and a step that would go below 0 returns false. After `len(t)` successful subtracts with equal lengths, the leftover sum is 0, so every count is 0.

## Complexity

- Time: O(n), where n is `len(s) + len(t)`. A length mismatch returns in O(1).
- Space: O(1) for lowercase English letters (at most 26 keys). O(k) if the alphabet is unbounded, with k the number of distinct characters in `s`.

## Edge cases

- Both empty: lengths match, no counts, return true.
- One empty: lengths differ, return false before counting.
- Same letters, different order: each subtract hits a positive count and finishes at 0.
- Extra copy in `t` with equal length (`ab` vs `aa`): the second `a` sees 0 and returns false.
- Lengths differ: return false on the length check.
- Letter in `t` absent from `s`: `get` returns 0, return false.
