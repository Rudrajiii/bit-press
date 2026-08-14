import json
from src.tree import HuffmanNode

class HuffmanTreeExporter:
    """
    serializes a Huffman tree structure into JSON format suitable for rendering.
    handles character escape formatting, path assignment, and node labeling.
    """
    
    @staticmethod
    def format_char(char: str | None) -> dict:
        """
        formats character into human-readable label and display code for visualizer.
        """
        if char is None:
            return {"label": "Internal", "raw": None, "type": "internal"}
        
        escapes = {
            ' ': {"label": "Space (␣)", "raw": " ", "type": "space"},
            '\n': {"label": "\\n (Newline)", "raw": "\n", "type": "control"},
            '\t': {"label": "\\t (Tab)", "raw": "\t", "type": "control"},
            '\r': {"label": "\\r (CR)", "raw": "\r", "type": "control"},
        }
        
        if char in escapes:
            return escapes[char]
        
        if not char.isprintable():
            return {"label": f"0x{ord(char):02X}", "raw": char, "type": "hex"}
        
        return {"label": f"'{char}'", "raw": char, "type": "char"}

    def node_to_dict(self, node: HuffmanNode | None, current_code: str = "", node_id: int = 1) -> tuple[dict | None, int]:
        """
        recursively converts a HuffmanNode tree into a nested dictionary with node IDs and codes.
        returns (node_dict, next_node_id).
        """
        if node is None:
            return None, node_id
        
        my_id = node_id
        next_id = node_id + 1
        
        formatted_char = self.format_char(node.char)
        
        left_dict = None
        right_dict = None
        
        if node.left:
            left_dict, next_id = self.node_to_dict(node.left, current_code + "0", next_id)
        if node.right:
            right_dict, next_id = self.node_to_dict(node.right, current_code + "1", next_id)
        
        # edge case: single distinct character in file
        code = current_code
        if node.is_leaf() and not current_code:
            code = "0"
            
        tree_dict = {
            "id": my_id,
            "char": node.char,
            "display_label": formatted_char["label"],
            "char_type": formatted_char["type"],
            "freq": node.freq,
            "code": code if node.is_leaf() else "",
            "is_leaf": node.is_leaf(),
            "left": left_dict,
            "right": right_dict
        }
        
        return tree_dict, next_id

    def export_tree_data(self, root: HuffmanNode | None, bit_stream: str = "", sample_text: str = "") -> dict:
        """
        exports tree dictionary, metadata, and optional bit stream simulation payload for visualizer consumption.
        """
        if root is None:
            return {
                "tree": None,
                "stats": {"total_nodes": 0, "leaves": 0, "max_depth": 0, "total_freq": 0},
                "leaves": [],
                "bit_stream": "",
                "sample_text": ""
            }
        
        tree_dict, _ = self.node_to_dict(root)
        
        leaves_list = []
        def collect_leaves(n):
            if not n:
                return
            if n["is_leaf"]:
                leaves_list.append({
                    "char": n["char"],
                    "display_label": n["display_label"],
                    "freq": n["freq"],
                    "code": n["code"]
                })
            else:
                collect_leaves(n["left"])
                collect_leaves(n["right"])
                
        collect_leaves(tree_dict)
        leaves_list.sort(key=lambda x: (-x["freq"], x["display_label"]))

        def get_depth(n):
            if not n:
                return 0
            return 1 + max(get_depth(n["left"]), get_depth(n["right"]))
        
        def count_nodes(n):
            if not n:
                return 0
            return 1 + count_nodes(n["left"]) + count_nodes(n["right"])

        return {
            "tree": tree_dict,
            "stats": {
                "total_nodes": count_nodes(tree_dict),
                "leaves": len(leaves_list),
                "max_depth": get_depth(tree_dict),
                "total_freq": root.freq if root else 0
            },
            "leaves": leaves_list,
            "bit_stream": bit_stream,
            "sample_text": sample_text
        }

