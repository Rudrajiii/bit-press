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

                                # HuffmanNode(char:str , freq:int)
            parent = HuffmanNode(None , left_child.freq + right_child.freq)
            parent.left = left_child
            parent.right = right_child
            # pushing parent node back to queue
            pq.push(parent)
        
        # this damn single node is the root
        # of entire tree...
        self.root = pq.pop()
        return self.root
    
    def traverse_and_map(self , current_node: HuffmanNode , current_path: str):
        """
        recursive func to walk the left and right pathway
        left pathway accumulate '0' and right pathway accumulate '1'
        """
        if current_node is None:
            return
        
        # imp edge case
        # if input contains only 1 distinct char
        if current_node.is_leaf() and current_node == self.root:
            self.bit_codes[current_node.char] = "0"
            return
        
        # base case when a char is finally encountered
        if current_node.is_leaf():
            self.bit_codes[current_node.char] = current_path
            return
        
        # traverse left and right paths recursively
        self.traverse_and_map(current_node.left , current_path + "0")
        self.traverse_and_map(current_node.right , current_path + "1")

    def generate_codes(self):
        """
        idea is to traverse into the generated tree
        starting from root to downwords to map every
        char to its corresponding bit-string code.
        """
        self.bit_codes = {}
        self.traverse_and_map(self.root , "")
        return self.bit_codes


        
