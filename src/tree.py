class HuffmanNode:
    """
    blue print for the tree node
    """
    def __init__(self , char:str , freq:int):
        self.char = char
        self.freq = freq
        self.left = None
        self.right = None
    
    def is_leaf(self):
        """
        true if the node has no child which 
        denotes a char endpoint
        """
        return self.left is None and self.right is None


class PriorityQueue:
    """
    basic pq implementation
    """
    def __init__(self):
        self.queue = []
    
    def push(self , node:HuffmanNode):
        inserted = False

        for i in range(len(self.queue)):
            if node.freq < self.queue[i].freq:
                self.queue.insert(i , node)
                inserted = True
                break
        
        if not inserted:
            self.queue.append(node)
    
    def pop(self):
        if self.is_empty():
            return None
        
        return self.queue.pop(0)
    
    def size(self):
        count = 0
        for _ in self.queue:
            count += 1
        return count
    
    def is_empty(self):
        return len(self.queue) == 0
    
    
