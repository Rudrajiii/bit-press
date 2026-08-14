import unittest
from src.file_handler import HuffmanFileHandler

class TestFileHandler(unittest.TestCase):
    """
    Unit tests for HuffmanFileHandler responsible for binary header serialization
    and deserialization (frequency map, padding count, and payload offset).
    """

    def setUp(self):
        self.handler = HuffmanFileHandler()

    def test_header_serialization_roundtrip(self):
        """Test 1: Header metadata round-trip serialization is 100% loss-free"""
        sample_freqs = {'a': 10, 'b': 255, 'c': 1024}
        sample_padding = 3

        header = self.handler.serialize_header(sample_freqs, sample_padding)
        recovered_freqs, recovered_padding, payload_start = self.handler.deserialize_header(header)

        self.assertEqual(recovered_padding, sample_padding)
        self.assertEqual(recovered_freqs, sample_freqs)
        self.assertEqual(payload_start, len(header))
        print(f"\n[PASSED] FileHandler: Header metadata round-trip ({len(header)} bytes) verified.")

    def test_multibyte_unicode_header(self):
        """Test 2: Multi-byte UTF-8 Unicode characters (emojis/accents) in header"""
        sample_freqs = {'🌐': 5, 'é': 12, 'z': 1}
        sample_padding = 5

        header = self.handler.serialize_header(sample_freqs, sample_padding)
        recovered_freqs, recovered_padding, _ = self.handler.deserialize_header(header)

        self.assertEqual(recovered_padding, sample_padding)
        self.assertEqual(recovered_freqs, sample_freqs)
        print("\n[PASSED] FileHandler: Multi-byte UTF-8 Unicode header serialization verified.")

if __name__ == "__main__":
    unittest.main()
