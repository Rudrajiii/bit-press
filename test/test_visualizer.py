import os
import sys
import unittest
import tempfile

from src.tree import HuffmanNode
from src.tree_engine import HuffmanTreeEngine
from src.frequency import FrequencyCounter
from visualizer.exporter import HuffmanTreeExporter
from visualizer.render_engine import HuffmanTreeRenderer
from visualizer.cli import Visualizer

class TestHuffmanVisualizer(unittest.TestCase):

    def setUp(self):
        self.exporter = HuffmanTreeExporter()
        self.renderer = HuffmanTreeRenderer()

    def test_char_formatting(self):
        self.assertEqual(self.exporter.format_char('a')["label"], "'a'")
        self.assertEqual(self.exporter.format_char(' ')["label"], "Space (␣)")
        self.assertEqual(self.exporter.format_char('\n')["label"], "\\n (Newline)")
        self.assertEqual(self.exporter.format_char('\t')["label"], "\\t (Tab)")
        self.assertEqual(self.exporter.format_char(None)["label"], "Internal")

    def test_tree_exporter(self):
        # build simple tree: 'a': 3, 'b': 1
        freq_map = {'a': 3, 'b': 1}
        engine = HuffmanTreeEngine()
        root = engine.build_tree(freq_map)
        
        data = self.exporter.export_tree_data(root)
        self.assertIsNotNone(data["tree"])
        self.assertEqual(data["stats"]["leaves"], 2)
        self.assertEqual(data["stats"]["total_freq"], 4)
        self.assertEqual(len(data["leaves"]), 2)

    def test_html_rendering(self):
        freq_map = {'A': 10, 'B': 5, 'C': 2}
        engine = HuffmanTreeEngine()
        root = engine.build_tree(freq_map)
        
        with tempfile.TemporaryDirectory() as tmpdir:
            out_html = os.path.join(tmpdir, "test_tree.html")
            saved = self.renderer.render_to_file(root, out_html, title="Test Case")
            
            self.assertTrue(os.path.exists(saved))
            with open(saved, 'r', encoding='utf-8') as f:
                content = f.read()
            self.assertIn("Huffman Tree Visualizer", content)
            self.assertIn("Test Case", content)
            self.assertIn("treeData", content)

    def test_cli_visualize_file(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            sample_txt = os.path.join(tmpdir, "sample.txt")
            out_html = os.path.join(tmpdir, "sample_tree.html")
            with open(sample_txt, 'w', encoding='utf-8') as f:
                f.write("hello huffman tree visualizer test!")
            
            saved = Visualizer.visualize_file(sample_txt, out_html)
            self.assertTrue(os.path.exists(saved))

if __name__ == "__main__":
    unittest.main()
