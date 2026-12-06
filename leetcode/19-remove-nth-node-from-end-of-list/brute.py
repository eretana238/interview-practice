class Solution:
    def removeNthFromEnd(self, head: ListNode | None, n: int) -> ListNode | None:
        # store nodes
        curr = head
        nodes = []
        while curr:
            nodes.append(curr)
            curr = curr.next

        # removing nth from end
        if n == len(nodes):
            return head.next

        nodes[-n-1].next = nodes[-n-1].next.next
        return head
