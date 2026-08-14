import sys
from src.app import HuffmanCompressorApp

def main():
    app: HuffmanCompressorApp = HuffmanCompressorApp()

    if len(sys.argv) < 3:
        print("Usage:")
        print("  Compress:   python main.py -c <input.txt> <output.huff> [--visualize]")
        print("  Decompress: python main.py -d <input.huff> <restored.txt> [--visualize]")
        print("  Visualize:  python main.py -v <input.txt | input.huff> [output.html]")
        return

    mode: str = sys.argv[1]

    if mode in ("-v", "--visualize"):
        input_file: str = sys.argv[2]
        output_file: str | None = sys.argv[3] if len(sys.argv) > 3 else None
        app.visualize_tree(input_file, output_file)
        return

    if len(sys.argv) < 4:
        print("[!] Invalid arguments. Run without flags to see usage.")
        return

    input_file: str = sys.argv[2]
    output_file: str = sys.argv[3]
    visualize_flag: bool = ("--visualize" in sys.argv or "-v" in sys.argv)

    if mode == "-c":
        app.compress_file(input_file, output_file, visualize=visualize_flag)
    elif mode == "-d":
        app.decompress_file(input_file, output_file, visualize=visualize_flag)
    else:
        print(f"[!] Unknown mode: {mode}")

if __name__ == "__main__":
    main()


