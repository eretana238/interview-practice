# 49. Group Anagrams

https://leetcode.com/problems/group-anagrams/

Group the strings in `strs` so each group holds anagrams of each other. Order of the groups, and order inside a group, does not matter.

## Approach

Build a 26-count for each string. That count is the signature of its letters. Anagrams share a signature, so they append to the same list.

The count is a list, and a list cannot be a dict key. `tuple(counts)` is the hashable form. `defaultdict(list)` creates the bucket the first time a signature appears.

A sorted string is the same idea and costs an extra log factor per word. The count skips that sort. Lowercase English letters make the 26 slots enough.

## Complexity

- Time: O(n·k), where n is the number of strings and k is the length of the longest string. Every character is read once.
- Space: O(n·k) for the grouped strings. Each key is 26 integers, so the keys are O(n) when every string is its own group.

## Edge cases

- One string: one group holding that string.
- Empty string: all 26 counts stay 0, so every `""` shares one group.
- All anagrams: one signature, one group.
- No shared letters: each string gets its own signature and its own group.
- Same letters, different order: the counts match, so they land together.
