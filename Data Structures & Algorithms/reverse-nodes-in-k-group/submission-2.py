# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        end = head
        start = None
        while end != None:
            prev = end
            stop = False
            for i in range(k*2 - 1):
                if i < k:
                    end = end.next
                if prev:
                    prev = prev.next
            
            if not prev:
                stop = True
                prev = end

            curr = head
            while curr != end:
                head = head.next
                curr.next = prev
                prev = curr
                curr = head

            if not start:
                start = prev

            if stop:
                break

        return start
