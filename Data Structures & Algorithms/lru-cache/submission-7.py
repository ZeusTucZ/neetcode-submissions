class Node:
    def __init__(self, key, value):
        self.key = key
        self.value = value
        self.right = self.left = None

class LRUCache:
    def __init__(self, capacity: int):
        self.cache = {}
        self.capacity = capacity
        self.head = self.tail = None

    def remove(self, node):
        if len(self.cache) == 1:
            self.left = self.right = None
        elif node == self.head:
            self.head = self.head.right
            self.head.left = None
            node.right = None
        elif node == self.tail:
            self.tail = self.tail.left
            node.left.right = None
            node.left = None
        else:
            node.left.right = node.right
            node.right.left = node.left
        
    def insert(self, node):
        if not self.head and not self.tail:
            self.head = self.tail = node
        else:
            self.tail.right = node
            node.left = self.tail
            self.tail = node

    def get(self, key: int) -> int:
        if key in self.cache:
            node = self.cache[key]
            self.remove(node)
            self.insert(node)
            return node.value

        return -1

    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            node = self.cache[key]
            self.remove(node)
            node.value = value
            self.insert(node)
            return
        
        if self.capacity == len(self.cache):
            node = self.head
            self.remove(node)
            del self.cache[node.key]

        node = Node(key, value)
        self.insert(node)
        self.cache[key] = node
            
