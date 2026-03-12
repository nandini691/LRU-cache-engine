class Node:
    def __init__(self,key,value):
        self.key = key
        self.value = value
        self.prev = None
        self.next = None

class LRUCache:

    def __init__(self,capacity):
        self.capacity = capacity
        self.cache = {}

        self.left = Node(0,0)
        self.right = Node(0,0)

        self.left.next = self.right
        self.right.prev = self.left

    def remove(self,node):

        prev = node.prev
        nxt = node.next

        prev.next = nxt
        nxt.prev = prev

    def insert(self,node):

        prev = self.right.prev
        prev.next = node
        node.prev = prev

        node.next = self.right
        self.right.prev = node

    def get(self,key):

        if key in self.cache:

            node = self.cache[key]

            self.remove(node)
            self.insert(node)

            return node.value

        return -1

    def put(self,key,value):

        if key in self.cache:

            self.remove(self.cache[key])

        node = Node(key,value)

        self.cache[key] = node

        self.insert(node)

        if len(self.cache) > self.capacity:

            lru = self.left.next

            self.remove(lru)

            del self.cache[lru.key]


# Test the LRU Cache
print("Creating LRU Cache with capacity 2")
cache = LRUCache(2)

print("\nPut (1, 1)")
cache.put(1, 1)

print("Put (2, 2)")
cache.put(2, 2)

print("Get key 1:", cache.get(1))

print("\nPut (3, 3) - this will evict key 2")
cache.put(3, 3)

print("Get key 2:", cache.get(2), "(not found)")
print("Get key 3:", cache.get(3))
print("Get key 1:", cache.get(1))

print("\nPut (4, 4) - this will evict key 3")
cache.put(4, 4)

print("Get key 3:", cache.get(3), "(not found)")
print("Get key 4:", cache.get(4))
print("Get key 1:", cache.get(1))
