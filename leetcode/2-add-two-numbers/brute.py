class Solution:
    def addTwoNumbers(self, l1: ListNode | None, l2: ListNode | None) -> ListNode | None:
        def reverse(node: ListNode | None) -> ListNode | None:
            prev = None
            while node:
                temp = node.next
                node.next = prev
                prev = node
                node = temp

            return prev

        def get_val(node: ListNode | None) -> int:
            res = ""
            while node:
                res += str(node.val)
                node = node.next
            return int(res)

        rl1 = reverse(l1)
        rl2 = reverse(l2)

        out = get_val(rl1) + get_val(rl2)

        out_str = str(out)
        head = ListNode(int(out_str[-1]))
        curr = head
        for i in range(len(out_str) - 2, -1, -1):
            node = ListNode(int(out_str[i]))
            curr.next = node
            curr = curr.next

        return head
