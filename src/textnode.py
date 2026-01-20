from enum import Enum
from htmlnode import LeafNode


class TextType(Enum): 
    PLAIN_TEXT = "plain"
    BOLD_TEXT = "bold"
    ITALIC_TEXT = "italic"
    CODE_TEXT = "code"
    LINK = "link"
    IMAGE = "image"


class TextNode:
    def __init__(self, text: str, text_type: TextType, url: str=None) -> None:
        self.text = text
        self.text_type = text_type
        self.url = url

    def __eq__(self, other: object) -> bool:
        return True if self.text == other.text and self.text_type == other.text_type and self.url == other.url else False

    def __repr__(self) -> str:
        return f"TextNode({self.text}, {self.text_type.value}, {self.url})"

    def to_html(self) -> LeafNode:
        value = self.text
        props = {}

        match self.text_type:
            case TextType.PLAIN_TEXT:
                tag = None
            case TextType.BOLD_TEXT:
                tag = "b"
            case TextType.ITALIC_TEXT:
                tag = "i"
            case TextType.CODE_TEXT:
                tag = "code"
            case TextType.LINK:
                tag = "a"
                props = {"href": self.url}
            case TextType.IMAGE:
                tag = "img"
                value = None
                props = {"src": url, "alt": self.text}
            case _:
                raise ValueError("TextType not supported")
        return LeafNode(tag, value, props)

