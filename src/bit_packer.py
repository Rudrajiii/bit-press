class BitPacker:
    def __init__(self):
        ...
    
    def pack(self , bit_string:str):
        """
        takes the binary string generating from tree_engine.py
        then pads it to make sure it maintains the count multiple of 8
        as computer only reads bits in multiple of 8 bits .

        then we are converting it into a bytearray (0-255)
        and returning a pair (packed_bytes , padding_count) 
        """
        packed_bytes = bytearray()

        # padding calculation
        bits_rem = len(bit_string) % 8
        padding_count = 0 if bits_rem == 0 else 8 - bits_rem

        bit_string += '0' * padding_count

        # process the bit string in chunk of 
        # 8 bits
        for i in range(0 , len(bit_string) , 8):
            byte_chunk = bit_string[i:i+8]

            # main conversion engine
            # convert 8 bits into 1 interger byte by bit-shifting
            '''
            let's say new bit = '1'
            and byte_value -> 1 in binary -> '00000001'
            so before shifting its -> '00000001'
            after shifting its (00000001 << 1) = 00000010
                           and 00000010 | 1 -> 0 | 1 -> 1 so , 00000011 -> 3
            '''
            byte_value = 0
            for bit in byte_chunk:
                byte_value = (byte_value << 1) | int(bit)

            packed_bytes.append(byte_value)
        
        return packed_bytes , padding_count
    
    def unpack(self , packed_bytes:bytes | bytearray , padding_count:int):
        """
        reverse process of packing where we will 
        give inputs as bytearray and padding count 
        and reconstruct the original binary string
        """
        bit_string = ""

        for byte in packed_bytes:
            byte_bits = ""
            temp = byte
            '''
            let's say temp = 10
            so in binary temp = 1010
            and byte_bits = ""
            so (1010 & 1) -> (0 & 1) -> "0" -> byte_bits = "0"
            and new temp = 101 as we have right shifted by 1 bit so 
                           1010 >> 1 -> 101
            so (101 & 1) -> (1 & 1) -> "1" -> byte_bits = "10"
            and so on...
            '''
            for _ in range(8):
                byte_bits = str(temp & 1) + byte_bits
                temp = temp >> 1
            bit_string += byte_bits
        # slice off padded bits to get the original playload bit!!
        if padding_count > 1:
            bit_string = bit_string[:-padding_count]

        return bit_string

        