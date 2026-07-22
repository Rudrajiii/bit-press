import setup_path
from src.file_handler import HuffmanFileHandler

def run_tests():
    print("Running Tests...")
    handler = HuffmanFileHandler()
    
    sample_freqs = {'a': 10, 'b': 255, 'c': 1024}
    sample_padding = 3
    
    # Serialize
    header = handler.serialize_header(sample_freqs, sample_padding)
    print(f"Serialized Header Byte Length: {len(header)} bytes")
    
    # Deserialize
    recovered_freqs, recovered_padding, payload_start = handler.deserialize_header(header)
    
    # Verification
    assert recovered_padding == sample_padding
    assert recovered_freqs == sample_freqs
    assert payload_start == len(header)
    print("[PASSED] Test 1: Header metadata round-trip serialization is 100% loss-free!")

if __name__ == "__main__":
    run_tests()



