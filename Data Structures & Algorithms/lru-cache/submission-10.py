class Node:
    def __init__(self, key, value):
        self.key = key
        self.value = value
        self.right = self.left = None

class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.cache = {}
        self.head = self.tail = None

    def remove(self, node):
        if len(self.cache) == 1:
            self.head = self.tail = None
        elif node == self.head:
            self.head = self.head.right
            self.head.left = None
            node.right = None
        elif node == self.tail:
            self.tail = self.tail.left
            self.tail.right = None
            node.left = None
        else:
            node.right.left = node.left
            node.left.right = node.right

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
        
        if len(self.cache) == self.capacity:
            node = self.cache[self.head.key]
            self.remove(node)
            del self.cache[node.key]

        node = Node(key, value)
        self.insert(node)
        self.cache[key] = node
