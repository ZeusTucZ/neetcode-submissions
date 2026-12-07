class Node:
    def __init__(self, key, value):
        self.key = key
        self.value = value
        self.right = None
        self.left = None

class LRUCache:
    def __init__(self, capacity):
        self.head = None
        self.tail = None
        self.cache = {}
        self.capacity = capacity

    def remove(self, node):
        if not node.left and not node.right:
            self.head = self.tail = None
            return

        if node == self.head:
            self.head = self.head.right
            self.head.left = None
        elif node == self.tail:
            self.tail = self.tail.left
            self.tail.right = None
        else:
            node.left.right, node.right.left = node.right, node.left

    def insert(self, node):
        if not self.head:
            self.head = self.tail = node
            return

        self.tail.right = node
        node.left = self.tail
        node.right = None

        self.tail = self.tail.right

    def get(self, key):
        if key in self.cache:
            node = self.cache[key]
            self.remove(node)
            self.insert(node)
            return node.value

        return -1

    def put(self, key, value):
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