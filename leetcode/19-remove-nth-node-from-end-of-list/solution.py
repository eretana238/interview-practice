class Solution:
    def removeNthFromEnd(self, head: ListNode | None, n: int) -> ListNode | None:
        curr = head
        counter = n
        while counter > 0:
            curr = curr.next
            counter -= 1

        if not curr:
            return head.next
        # curr is n nodes ahead of head
        prev = head
        while curr.next:
            curr = curr.next
            prev = prev.next

        prev.next = prev.next.next
        return head
