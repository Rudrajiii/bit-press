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
        
        # rest will do later....

        
