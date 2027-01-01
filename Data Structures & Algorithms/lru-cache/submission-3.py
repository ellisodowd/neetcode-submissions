class Link:
    def __init__(self, key, value, prev=None, next=None):
        self.key = key
        self.value = value
        self.next = next
        self.prev = prev
    
    # def display(self):
    #     print("___start___")
    #     current = self
    #     print(current.value)
    #     current = current.next
    #     while current.value != "sentinel":
    #         print(current.value)
    #         current = current.next
    #     print("___end___")


class LRUCache:
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.size = 0
        self.store = {}
        self.sentinel = Link("sentinel", "sentinel")
        self.sentinel.prev = self.sentinel
        self.sentinel.next = self.sentinel

    def move_to_front(self, key):
        link = self.store[key][0]
        prev = link.prev
        next = link.next
        
        #remove from list
        next.prev = prev
        prev.next = next
        
        #move to front
        link.prev = self.sentinel
        link.next = self.sentinel.next
        link.next.prev = link
        self.sentinel.next = link
        
        return link

    def add_to_front(self, key, value):
        link = Link(key, value, prev=self.sentinel, next=self.sentinel.next)
        link.next.prev = link
        self.sentinel.next = link
        return link


    def get(self, key: int) -> int:
        if key in self.store:
            self.move_to_front(key)
            return self.store[key][1]
        else:
            return -1
        

    def put(self, key: int, value: int) -> None:
        if key in self.store:
            link = self.store[key][0]
            self.store[key][1] = value
            self.move_to_front(key)
        else:
            link = self.add_to_front(key, value)
            self.store[key] = [link, value]
            if self.size < self.capacity:
                self.size += 1
            else:
                LRU = self.sentinel.prev
                del self.store[LRU.key]
                LRU.prev.next = self.sentinel
                self.sentinel.prev = LRU.prev

                #evict
        
