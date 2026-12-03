# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        head = ListNode()
        tail = head

        val = 0
        while l1 and l2:
            val = l1.val + l2.val + val

            if val >= 10:
                rem = val % 10
                node = ListNode(rem)
                val = val // 10
            else:
                node = ListNode(val)
                val = 0

            tail.next = node
            tail = tail.next

            l1 = l1.next
            l2 = l2.next

        while l1:
            val = val + l1.val
            if val >= 10:
                rem = val % 10
                node = ListNode(rem)
                val = val // 10
            else:
                node = ListNode(val)
                val = 0

            tail.next = node
            tail = tail.next

            l1 = l1.next

        while l2:
            val = val + l2.val
            if val >= 10:
                rem = val % 10
                node = ListNode(rem)
                val = val // 10
            else:
                node = ListNode(val)
                val = 0

            tail.next = node
            tail = tail.next

            l2 = l2.next

        if val == 1:
            tail.next = ListNode(1)

        return head.next