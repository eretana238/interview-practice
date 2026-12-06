class Solution:
    def copyRandomList(self, head: "Optional[Node]") -> "Optional[Node]":
        curr = head
        new_list = {}
        while curr:
            new_list[curr] = Node(curr.val)
            curr = curr.next
        curr = head
        while curr:
            if curr.next in new_list:
                new_list[curr].next = new_list[curr.next]
            if curr.random in new_list:
                new_list[curr].random = new_list[curr.random]
            curr = curr.next

        return new_list[head] if new_list else None
