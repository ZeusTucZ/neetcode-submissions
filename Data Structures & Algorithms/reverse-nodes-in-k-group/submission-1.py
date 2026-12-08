# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        end = head
        llists = []
        while end != None:
            stop = False
            for i in range(k):
                if end == None:
                    stop = True
                    break
                end = end.next

            if stop:
                llists.append(head)
                break

            curr = head
            prev = None
            while curr != end:
                head = head.next
                curr.next = prev
                prev = curr
                curr = head

            llists.append(prev)

        head = llists[0]
        for i in range(len(llists) - 1):
            curr = llists[i]
            while curr.next:
                curr = curr.next
            
            curr.next = llists[i + 1]

        return head

