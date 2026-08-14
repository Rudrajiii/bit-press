import unittest
from src.tree import HuffmanNode, PriorityQueue
from src.tree_engine import HuffmanTreeEngine

class TestHuffmanTree(unittest.TestCase):
    """
    Unit tests for HuffmanNode, PriorityQueue, and HuffmanTreeEngine
    responsible for building min-heap priority queue and optimal prefix trees.
    """

    def setUp(self):
        self.engine = HuffmanTreeEngine()
        self.pq = PriorityQueue()

    def test_leaf_node_validation(self):
        """Test 1: Leaf node detection logic (is_leaf)"""
        leaf = HuffmanNode('a', 5)
        parent = HuffmanNode(None, 10)
        parent.left = leaf

        self.assertTrue(leaf.is_leaf())
        self.assertFalse(parent.is_leaf())
        print("\n[PASSED] HuffmanTree: Leaf node validation verified.")

    def test_priority_queue_order_logic(self):
        """Test 2: Min-heap PriorityQueue sorting order priority (lowest frequency out first)"""
        node_high = HuffmanNode('z', 50)
        node_low = HuffmanNode('a', 5)
        node_mid = HuffmanNode('m', 20)

        self.pq.push(node_high)
        self.pq.push(node_low)
        self.pq.push(node_mid)

        self.assertEqual(self.pq.size(), 3)

        first_out = self.pq.pop()
        second_out = self.pq.pop()
        third_out = self.pq.pop()

        self.assertEqual((first_out.char, first_out.freq), ('a', 5))
        self.assertEqual((second_out.char, second_out.freq), ('m', 20))
        self.assertEqual((third_out.char, third_out.freq), ('z', 50))
        self.assertTrue(self.pq.is_empty())
        print("\n[PASSED] HuffmanTree: Priority Queue min-heap sorting order verified.")

    def test_tree_engine_pipeline(self):
        """Test 3: HuffmanTreeEngine builds tree and assigns shorter codes to higher frequencies"""
        sample_freq = {'h': 1, 'e': 1, 'o': 1, 'l': 5}
        self.engine.build_tree(sample_freq)
        gen_codes = self.engine.generate_codes()

        # Higher frequency character 'l' (freq 5) must receive a shorter bit code than 'h' (freq 1)
        self.assertLess(len(gen_codes['l']), len(gen_codes['h']))
        print("\n[PASSED] HuffmanTree: Tree Engine code length allocation verified.")

if __name__ == "__main__":
    unittest.main()