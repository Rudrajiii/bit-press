from src.tree import HuffmanNode , PriorityQueue


class HuffmanTreeEngine:
    def __init__(self):
        self.root = None
        self.bit_codes = {}
    
    def build_tree(self , frequency_map: dict[str , int]):
        """
        the idea is to take a freq map as input and process it
        through a priority queue and built the final huffman tree layout.
        """
        if not frequency_map:
            self.root = None
            return None
        
        pq = PriorityQueue()

        # wrapping up all the chars in HuffmanNode and pushing to the queue
        for char , freq in frequency_map.items():
            pq.push(HuffmanNode(char , freq))
        
        # lets loop untill we only have a master root node
        while pq.size() > 1:
            left_child = pq.pop()
            right_child = pq.pop()

            parent = HuffmanNode(None , left_child.freq + right_child.freq)
            parent.left = left_child
            parent.right = right_child
            # pushing parent node back to queue
            pq.push(parent)
        
        # this damn single node is the root
        # of entire tree...
        self.root = pq.pop()
        return self.root


        
