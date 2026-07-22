import sys
from src.app import HuffmanCompressorApp

def main():
    app:HuffmanCompressorApp = HuffmanCompressorApp()

    if len(sys.argv) < 4:
        print("Usage:")
        print("  Compress:   python main.py -c <input.txt> <output.huff>")
        print("  Decompress: python main.py -d <input.huff> <restored.txt>")
        return

    mode:str = sys.argv[1]
    input_file:str = sys.argv[2]
    output_file:str = sys.argv[3]

    if mode == "-c":
        app.compress_file(input_file, output_file)
    elif mode == "-d":
        app.decompress_file(input_file, output_file)
    else:
        print(f"[!] Unknown mode: {mode}")

if __name__ == "__main__":
    main()

