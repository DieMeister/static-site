from textnode import TextNode, TextType
from htmlnode import HTMLNode

def main() -> None:
    node = TextNode("Some Text", TextType.LINK, "https://google.com")
    print(node)
    node2 = HTMLNode()
    print(node2)


main()
