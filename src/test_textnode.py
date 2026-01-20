import unittest

from textnode import TextNode, TextType


class TestTextNode(unittest.TestCase):
    def test_eq(self):
        # check if Nodes without lik are equal
        node = TextNode("This is a text node", TextType.BOLD_TEXT)
        node2 = TextNode("This is a text node", TextType.BOLD_TEXT)
        self.assertEqual(node, node2)
        # check if Nodes with link are equal
        node3 = TextNode("This is a text node", TextType.LINK, "https://")
        node4 = TextNode("This is a text node", TextType.LINK, "https://")
        self.assertEqual(node3, node4)
        # check if Nodes with different text are not equal
        node5 = TextNode("This is a text", TextType.PLAIN_TEXT)
        node6 = TextNode("This is a different text", TextType.PLAIN_TEXT)
        self.assertNotEqual(node5, node6)
        # check if Nodes with different text types are not equal 
        node7 = TextNode("This is a text", TextType.PLAIN_TEXT)
        node8 = TextNode("This is a text", TextType.BOLD_TEXT)
        self.assertNotEqual(node7, node8)
        # check if Nodes with different links are not equal
        node9 = TextNode("This is a link", TextType.LINK, "https://google.com")
        node10 = TextNode("This is a link", TextType.LINK, "https://boot.dev")
        self.assertNotEqual(node9, node10)

    def test_to_html(self):
        node = TextNode("This is a text node", TextType.PLAIN_TEXT)
        html_node = node.to_html()
        self.assertEqual(html_node.tag, None)
        self.assertEqual(html_node.value, "This is a text node")

if __name__ == "__main__":
    unittest.main()
