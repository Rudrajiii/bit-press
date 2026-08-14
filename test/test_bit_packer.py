import unittest
from src.bit_packer import BitPacker

class TestBitPacker(unittest.TestCase):
    """
    Unit tests for BitPacker component responsible for packing binary string representations
    into byte arrays and unpacking bytes back into binary strings.
    """

    def setUp(self):
        self.packer = BitPacker()

    def test_exact_byte_packing(self):
        """Test 1: Packing an exact 8-bit string ('01000001' = ASCII 65 = 'A')"""
        bit_str = "01000001"
        packed, padding = self.packer.pack(bit_str)
        self.assertEqual(list(packed), [65])
        self.assertEqual(padding, 0)
        print("\n[PASSED] BitPacker: Exact 8-bit byte boundary packing verified.")

    def test_padding_logic(self):
        """Test 2: Bit length non-multiple of 8 requires padding bits calculation"""
        bit_str_2 = "1111111100"
        packed_2, padding_2 = self.packer.pack(bit_str_2)
        self.assertEqual(padding_2, 6)
        self.assertEqual(list(packed_2), [255, 0])
        print("\n[PASSED] BitPacker: Non-8-bit padding calculation verified.")

    def test_roundtrip_pack_unpack(self):
        """Test 3: Round-trip (Pack -> Unpack) produces original binary bit string"""
        original_bits = "1010101110011"
        packed_3, pad_3 = self.packer.pack(original_bits)
        unpacked_bits = self.packer.unpack(packed_3, pad_3)
        self.assertEqual(unpacked_bits, original_bits)
        print("\n[PASSED] BitPacker: Lossless round-trip pack and unpack verified.")

if __name__ == "__main__":
    unittest.main()
