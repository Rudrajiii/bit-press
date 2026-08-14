import os
import sys
from src.frequency import FrequencyCounter
from src.tree_engine import HuffmanTreeEngine
from src.bit_packer import BitPacker
from src.file_handler import HuffmanFileHandler
from visualizer.render_engine import HuffmanTreeRenderer
from visualizer.cli import Visualizer

class HuffmanCompressorApp:
    def __init__(self):
        self.freq_counter:FrequencyCounter    = FrequencyCounter()
        self.tree_engine:HuffmanTreeEngine    = HuffmanTreeEngine()
        self.packer:BitPacker                 = BitPacker()
        self.file_handler:HuffmanFileHandler  = HuffmanFileHandler()
        self.renderer:HuffmanTreeRenderer     = HuffmanTreeRenderer()
    
    def compress_file(self , input_filepath:str , output_filepath:str , visualize:bool = False):
        """
        orchestrates the compression pipeline:
        1. read text -> 2. analyze freq -> 3. build tree & codes ->
        4. encode to bit string -> 5. pack bits -> 6. write header + paylod to disk.
        """
        print(f"[*] Reading file: {input_filepath}")

        with open(input_filepath , 'r' , encoding='utf-8') as f:
            text:str = f.read()
        
        if not text:
            print("[!] File is empty. Aborting Compression.")
            return
        
        freq_map = self.freq_counter.analyze(text)
        self.tree_engine.build_tree(freq_map)
        bit_codes = self.tree_engine.generate_codes()

        encoded_bit_str = "".join(bit_codes[char] for char in text)
        packed_payload , padding_count = self.packer.pack(encoded_bit_str)

        header_bytes = self.file_handler.serialize_header(freq_map , padding_count)

        with open(output_filepath , 'wb') as f:
            f.write(header_bytes)
            f.write(packed_payload)
        
        original_size = os.path.getsize(input_filepath)
        comp_size = os.path.getsize(output_filepath)
        ratio = (1 - (comp_size / original_size)) * 100 if original_size > 0 else 00

        print(f"[DONE] Compressed successfully!")
        print(f"    Original Size:   {original_size} bytes")
        print(f"    Compressed Size: {comp_size} bytes")
        print(f"    Space Saved:     {ratio:.2f}%\n")

        if visualize:
            self.visualize_tree(input_filepath)
    
    def decompress_file(self, input_filepath:str , output_filepath:str , visualize:bool = False):
        """
        orchestrates the decompression pipeline:
        1. read binary -> 2. deserialize header -> 3. unpack bit string ->
        4. traverse tree to reconstruct text -> 5. write restored text to disk.
        """
        print(f"[*] Reading compressed file: {input_filepath}")
        with open(input_filepath, 'rb') as f:
            raw_bytes:bytes | bytearray = f.read()

        if not raw_bytes:
            print("[!] File is empty. Aborting decompression.")
            return

        freq_map, padding_count, payload_start = self.file_handler.deserialize_header(raw_bytes)
        packed_payload = raw_bytes[payload_start:]

        bit_string = self.packer.unpack(packed_payload, padding_count)

        self.tree_engine.build_tree(freq_map)
        root_node  = self.tree_engine.root

        restored_text = []
        current_node = root_node

        # edge case
        # if file only contains one type of char
        # then no need to traverse
        if root_node.is_leaf():
            restored_text = [root_node.char] * freq_map[root_node.char]
        else:
            # traverse bit by bit to get the chars
            for bit in bit_string:
                current_node = current_node.left if bit == '0' else current_node.right
                if current_node.is_leaf():
                    restored_text.append(current_node.char)
                    current_node = root_node  

        restored_content = "".join(restored_text)

        with open(output_filepath, 'w', encoding='utf-8') as f:
            f.write(restored_content)

        print(f"[DONE] Decompressed successfully!")
        print(f"    Restored File: {output_filepath}\n")

        if visualize:
            self.visualize_tree(input_filepath)

    def visualize_tree(self, input_filepath: str, output_html_path: str | None = None) -> str:
        """
        Renders the Huffman Tree generated for a text file or .huff file into HTML.
        """
        return Visualizer.visualize_file(input_filepath, output_html_path)

        
