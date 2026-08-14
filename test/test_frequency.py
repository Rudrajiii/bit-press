import unittest
from src.frequency import FrequencyCounter

class TestFrequencyCounter(unittest.TestCase):
    """
    Unit tests for FrequencyCounter responsible for analyzing text input
    and generating accurate character frequency mappings.
    """

    def setUp(self):
        self.counter = FrequencyCounter()

    def test_frequency_analysis(self):
        """Test 1: Character frequency counting accuracy"""
        self.counter.analyze("hello")
        self.assertEqual(self.counter.get_frequency('l'), 2)
        self.assertEqual(self.counter.get_frequency('h'), 1)
        self.assertEqual(self.counter.get_frequency('x'), 0)
        print("\n[PASSED] FrequencyCounter: Character frequency counts verified.")

    def test_empty_input_reset(self):
        """Test 2: Empty input string resets internal frequency map"""
        self.counter.analyze("")
        self.assertEqual(self.counter.get_all_frequencies(), {})
        print("\n[PASSED] FrequencyCounter: Empty input state reset verified.")

    def test_spaces_and_case_sensitivity(self):
        """Test 3: Spaces and case sensitivity handling"""
        self.counter.analyze("A a ")
        self.assertEqual(self.counter.get_frequency('A'), 1)
        self.assertEqual(self.counter.get_frequency('a'), 1)
        self.assertEqual(self.counter.get_frequency(' '), 2)
        print("\n[PASSED] FrequencyCounter: Case sensitivity and space counting verified.")

if __name__ == "__main__":
    unittest.main()
