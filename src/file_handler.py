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
        idea is to convert the frequency map and padding count
        into a raw binary header 
        format is : [padding_byte][char][4-byte freq]...[delimiter \x00\x00]
        """
        header_bytes = bytearray()

        header_bytes.append(padding_count)

        for char , freq in frequency_map.items():
            header_bytes.append(ord(char))

            # breakdown the 32-bit integer into 4 distinct bytes (Big Endian)
            # eg. char = 'a' freq = 1000
            # 1000 = 00000000 00000000 00000011 11101000
            #           0        0        3        232
            header_bytes.append((freq >> 24) & 0xFF)
            header_bytes.append((freq >> 16) & 0xFF)
            header_bytes.append((freq >> 8) & 0xFF)
            header_bytes.append(freq & 0xFF)

        header_bytes.extend(b'\x00\x00')
        return header_bytes
    
    def deserialize_header(self , raw_bytes: bytes | bytearray):
        """
        extracts frequency map and padding count from raw file bytes,
        and returns the index where the compressed payload starts.
        returns: (frequency_map, padding_count, payload_start_index)
        """
        padding_count = raw_bytes[0]
        frequency_map = {}

        index = 1

        while index < len(raw_bytes):
            # stop once we rich the delimiter
            if raw_bytes[index:index+2] == b'\x00\x00':
                index += 2
                break
             
            char = chr(raw_bytes[index])
            index += 1

            '''
        let's see how this bit manipulations stitch them togather
        raw_bytes = [0 0 3 232]
        raw_bytes[index] << 24 -> takes 0 and left shift by 24 bits -> 00000000 00000000 00000000 00000000
        raw_bytes[index+1] << 16 -> takes 0 and left shift by 16 bits -> 00000000 00000000 00000000 00000000
        raw_bytes[index+2] << 8 -> takes 3 and left shift by 8 bits -> 00000000 00000000 00000011 00000000
        raw_bytes[index+3] -> takes 232 at the bottom slot -> 00000000 00000000 00000000 11101000

        now OR'ing them we can get the original 32-bit integer

            00000000 00000000 00000000 00000000
          | 00000000 00000000 00000000 00000000
          | 00000000 00000000 00000011 00000000
          | 00000000 00000000 00000000 11101000
          -------------------------------------
          = 00000000 00000000 00000011 11101000
            '''

            freq = (raw_bytes[index] << 24) | \
                   (raw_bytes[index + 1] << 16) | \
                   (raw_bytes[index + 2] << 8) | \
                    raw_bytes[index + 3]
            index += 4

            frequency_map[char] = freq
        
        return frequency_map , padding_count , index
