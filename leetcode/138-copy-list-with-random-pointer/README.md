# 138. Copy List with Random Pointer

https://leetcode.com/problems/copy-list-with-random-pointer/

Deep-copy a list whose nodes have `next` and `random`. `random` may point at any node in the list, or at nothing. Every pointer in the copy must land on a new node. Return the head of the copy. An empty list returns `None`.

## Approach

Two passes and a map from each original node to its copy.

The first pass walks `next` and creates `Node(curr.val)` for every node. The map keys are the original nodes, not their values, so two nodes with the same value stay distinct. Pointers are left unset.

`random` can point backward, forward, or at the node itself, so the copies have to exist before any pointer is wired. The second pass walks the original list again. `new_list[curr].next` becomes `new_list[curr.next]` when `next` is a real node. Same lookup for `random`.

`None` is not a key. The `in` check skips it, and a new node's `next` and `random` already start as `None`.

Return `new_list[head]`. An empty input never fills the map, so return `None`.

## Complexity

- Time: O(n). Each node is visited twice, and each map lookup is O(1).
- Space: O(n) for the map. The copied list is the output.

## Edge cases

- Empty list: the map stays empty, return `None`.
- `random` is `None`: the `in` check fails, so the copy's `random` stays `None`.
- `random` points at this same node: the first pass already stored the copy, so the second pass points `random` at that copy.
- `random` points at an earlier node: that copy is already in the map.
- Duplicate values: the map is keyed by node identity, so equal values do not collapse into one copy.
