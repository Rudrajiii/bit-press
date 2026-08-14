import os
import sys
from src.frequency import FrequencyCounter
from src.tree_engine import HuffmanTreeEngine
from src.file_handler import HuffmanFileHandler
from visualizer.render_engine import HuffmanTreeRenderer

class Visualizer:
    '''
    huffman tree visualizer class
    with fixed size of bit_stream
    '''
    @staticmethod
    def visualize_file(input_filepath: str, output_filepath: str | None = None) -> str:
        """
        Builds Huffman Tree from plain text or compressed .huff header and exports visual HTML tree.
        """
        if not os.path.exists(input_filepath):
            print(f"[!] Input file does not exist: {input_filepath}")
            sys.exit(1)

        filename = os.path.basename(input_filepath)
        base_name = os.path.splitext(filename)[0]

        if output_filepath is None or output_filepath.endswith((".huff", ".txt", ".bin")):
            output_dir = os.path.join(os.getcwd(), "visualizations")
            output_filepath = os.path.join(output_dir, f"{base_name}_tree.html")
        elif not output_filepath.endswith((".html", ".htm")):
            output_filepath = f"{output_filepath}.html"


        tree_engine = HuffmanTreeEngine()
        freq_map = {}
        sample_text = ""
        bit_stream = ""
        ALLOW_MAX_SIMULATION_BITS = 5000
        SAMPLE_TEXT_LIMIT = 2000

        if input_filepath.endswith(".huff"):
            print(f"[*] Extracting header from compressed file: {input_filepath}")
            with open(input_filepath, 'rb') as f:
                raw_bytes = f.read()
            file_handler = HuffmanFileHandler()
            freq_map, padding_count, payload_start = file_handler.deserialize_header(raw_bytes)
            from src.bit_packer import BitPacker
            packer = BitPacker()
            full_bit_stream = packer.unpack(raw_bytes[payload_start:], padding_count)
            bit_stream = full_bit_stream[:ALLOW_MAX_SIMULATION_BITS]
        else:
            print(f"[*] Reading text file: {input_filepath}")
            with open(input_filepath, 'r', encoding='utf-8', errors='ignore') as f:
                text = f.read()
            freq_counter = FrequencyCounter()
            freq_map = freq_counter.analyze(text)

            sample_text = text[:SAMPLE_TEXT_LIMIT]

        print(f"[*] Building Huffman Tree for {len(freq_map)} distinct characters...")
        root = tree_engine.build_tree(freq_map)
        bit_codes = tree_engine.generate_codes()

        if not bit_stream and sample_text:
            bit_stream = "".join(bit_codes.get(char, "") for char in sample_text)[:ALLOW_MAX_SIMULATION_BITS]

        renderer = HuffmanTreeRenderer()
        saved_path = renderer.render_to_file(root, output_filepath, title=filename, bit_stream=bit_stream, sample_text=sample_text)

        
        print(f"[DONE] Generated visual Huffman tree structure!")
        print(f"    Output HTML: {saved_path}")
        return saved_path
