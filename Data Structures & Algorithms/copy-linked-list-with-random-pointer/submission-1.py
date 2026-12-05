"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        mapping = {}

        new = Node(0)
        tail = new
        curr = head
        while curr:
            copy = Node(curr.val)
            mapping[curr] = copy
            tail.next = copy
            tail = tail.next
            curr = curr.next

        new = new.next
        tail = new
        curr = head
        while curr:
            if curr.random in mapping:
                tail.random = mapping[curr.random]
            tail = tail.next
            curr = curr.next

        return new
