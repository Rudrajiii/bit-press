import setup_path
from src.tree import HuffmanNode , PriorityQueue


def run_tests():
    """
    # Test 1: Leaf node detection
    # Test 2: Custom Queue sorting priority
    """

    print("Running Tests...")

    leaf = HuffmanNode('a', 5)
    parent = HuffmanNode(None, 10)
    parent.left = leaf
    
    assert leaf.is_leaf() is True
    assert parent.is_leaf() is False
    print("[PASSED] Test Case 1 (Leaf Node Validation) Passed!")

    
    pq = PriorityQueue()
    
    node_high = HuffmanNode('z', 50)
    node_low = HuffmanNode('a', 5)
    node_mid = HuffmanNode('m', 20)
    
    pq.push(node_high)
    pq.push(node_low)
    pq.push(node_mid)
    
    assert pq.size() == 3
    
    # should be 5 -> 20 -> 50
    first_out = pq.pop()
    second_out = pq.pop()
    third_out = pq.pop()
    
    assert first_out.char == 'a' and first_out.freq == 5
    assert second_out.char == 'm' and second_out.freq == 20
    assert third_out.char == 'z' and third_out.freq == 50
    assert pq.is_empty() is True
    
    print("[PASSED] Test Case 2 (Priority Queue Order Logic) Passed!")
    print("\nAll Tests Passed!")

if __name__ == "__main__":
    run_tests()