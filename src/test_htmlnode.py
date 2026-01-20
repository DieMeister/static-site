import unittest
from htmlnode import HTMLNode, LeafNode, ParentNode


class TestHTMLNode(unittest.TestCase):
    def test_to_html(self):
        node = HTMLNode()
        with self.assertRaises(NotImplementedError):
            node.to_html()

    def test_props_to_html(self):
        node = HTMLNode()
        self.assertEqual(node.props_to_html(), "")

        node2 = HTMLNode(props={
            "href": "https://www.google.com",
            "target": "_blank",
        })
        self.assertEqual(node2.props_to_html(), ' href="https://www.google.com" target="_blank"')
        self.assertNotEqual(node2.props_to_html(), "")


class TestParentNode(unittest.TestCase):
    def test_errors(self):
        node = ParentNode(None, None)
        with self.assertRaises(ValueError):
            node.to_html()

        node2 = ParentNode("p", None)
        with self.assertRaises(ValueError):
            node2.to_html()

    def test_to_html(self):
        node = ParentNode("p",[
            LeafNode("b", "Bold text"),
            LeafNode(None, "Normal text"),
            LeafNode("i", "italic text"),
            LeafNode(None, "Normal text"),
        ])
        self.assertEqual(node.to_html(), "<p><b>Bold text</b>Normal text<i>italic text</i>Normal text</p>")

        node2 = ParentNode("div", [])
        node3 = ParentNode("p", [
            LeafNode("b", "Bold text"),
            LeafNode(None, "Normal text"),
            LeafNode("i", "italic text"),
            LeafNode(None, "Normal text"),
            node2
        ])
        self.assertEqual(node3.to_html(), "<p><b>Bold text</b>Normal text<i>italic text</i>Normal text<div></div></p>")


        node4 = ParentNode("div", [LeafNode("p", "Text")])
        node5 = ParentNode("p", [
            LeafNode("b", "Bold text"),
            LeafNode(None, "Normal text"),
            LeafNode("i", "italic text"),
            LeafNode(None, "Normal text"),
            node4
        ])
        self.assertEqual(node5.to_html(), "<p><b>Bold text</b>Normal text<i>italic text</i>Normal text<div><p>Text</p></div></p>")
        


class TestLeafNode(unittest.TestCase):
    def test_to_html(self):
        node = LeafNode(None, None)
        with self.assertRaises(ValueError):
            node.to_html()

        node2 = LeafNode(None, "Some Value")
        self.assertEqual(node2.to_html(), "Some Value")

        node3 = LeafNode("p", "Some Value", {"href": "https://boot.dev"})
        self.assertEqual(node3.to_html(), '<p href="https://boot.dev">Some Value</p>')


if __name__ == "__main__":
    unittest.main()
