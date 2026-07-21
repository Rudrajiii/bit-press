import setup_path
from src.bit_packer import BitPacker

def run_tests():
    print("Running Tests...")

    '''
    # Test 1: Exact 8-bit boundary ('01000001' = ASCII 65 = 'A')
    # Test 2: Padding logic (10 bits requires 6 padding bits -> 2 full bytes)
    # Test 3: Round-trip (Pack -> Unpack produces original string)
    '''

    packer = BitPacker()

    bit_str = "01000001"
    packed , padding = packer.pack(bit_str)
    assert list(packed) == [65]
    assert padding == 0
    print("[PASSED] Test 1 Passed: Exact byte packing works!")

    bit_str_2 = "1111111100"
    packed_2, padding_2 = packer.pack(bit_str_2)
    assert padding_2 == 6
    assert list(packed_2) == [255, 0]
    print("[PASSED] Test 2 Passed: Padding logic works!")

    original_bits = "1010101110011"
    packed_3, pad_3 = packer.pack(original_bits)
    unpacked_bits = packer.unpack(packed_3, pad_3)
    assert unpacked_bits == original_bits
    print("[PASSED] Test 3 Passed: Round-trip pack/unpack matches perfectly!")

if __name__ == "__main__":
    run_tests()
