class HuffmanFileHandler:
    '''
    why this serialization is needed?
    Imagine you compress a text file into a .huff binary file and email it to a friend. When your friend runs the decompress() program on their computer,
    the program reads a stream of bits like 01101....
    problem: The decompressor has no idea what 01 or 10 stands for because it doesn't have the original Huffman Tree,
    to solve this without using high-level modules like json or pickle, we must create a Binary Header at the very beginning of the .huff file.
    Our file layout will look like this: [padding_byte][char][4-byte freq]...[delimiter \x00\x00]
    '''
    def __init__(self):
        ...
    
    def serialize_header(self , frequency_map: dict[str , int], padding_count:int):
        """
        converts frequency map and padding count into a binary header.
        supports full UTF-8 Unicode characters (including emojis, symbols, multi-byte chars).
        format: [padding_byte] [1-byte char_len][char_utf8_bytes][4-byte freq] ... [delimiter 0x00]
        """
        header_bytes = bytearray()

        header_bytes.append(padding_count)

        for char , freq in frequency_map.items():
            char_bytes = char.encode('utf-8')
            header_bytes.append(len(char_bytes))
            header_bytes.extend(char_bytes)

            # breakdown the 32-bit integer into 4 distinct bytes (Big Endian)
            header_bytes.append((freq >> 24) & 0xFF)
            header_bytes.append((freq >> 16) & 0xFF)
            header_bytes.append((freq >> 8) & 0xFF)
            header_bytes.append(freq & 0xFF)

        # 0x00 length byte marks the end of header
        header_bytes.append(0x00)
        return header_bytes
    
    def deserialize_header(self , raw_bytes: bytes | bytearray):
        """
        extracts frequency map and padding count from raw file bytes,
        and returns the index where the compressed payload starts.
        returns: (frequency_map, padding_count, payload_start_index)
        """
        if not raw_bytes or len(raw_bytes) < 2:
            raise ValueError("[!] Invalid or empty .huff compressed file format.")

        padding_count = raw_bytes[0]
        frequency_map = {}

        index = 1

        while index < len(raw_bytes):
            char_len = raw_bytes[index]
            index += 1

            if char_len == 0:
                # 0x00 delimiter reached
                break

            if index + char_len + 4 > len(raw_bytes):
                raise ValueError("[!] Corrupted .huff header: Unexpected EOF while parsing character metadata.")

            char_bytes = raw_bytes[index : index + char_len]
            index += char_len

            try:
                char = char_bytes.decode('utf-8')
            except UnicodeDecodeError as e:
                raise ValueError(f"[!] Corrupted .huff header: Invalid UTF-8 character encoding. Details: {e}")

            freq = (raw_bytes[index] << 24) | \
                   (raw_bytes[index + 1] << 16) | \
                   (raw_bytes[index + 2] << 8) | \
                    raw_bytes[index + 3]
            index += 4

            frequency_map[char] = freq

        return frequency_map , padding_count , index


