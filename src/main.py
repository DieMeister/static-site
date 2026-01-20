from textnode import TextNode, TextType


def main() -> None:
    node = TextNode("Some Text", TextType.LINK, "https://google.com")
    print(node)


main()
