class HTMLNode:
    def __init__(self, tag: str | None=None, value: str | None=None, children: list["HTMLNode"] | None=None, props: dict[str, str] | None=None) -> None:
        self.tag = tag
        self.value = value
        self.children = children
        self.props = props

    def to_html(self):
        raise NotImplementedError

    def props_to_html(self) -> str:
        html = ""
        if self.props is None:
            return html
        for i in self.props:
            html = f'{html} {i}="{self.props[i]}"'
        return html

    def __repr__(self) -> str:
        return f"HTMLNode(tag={self.tag}, value={self.value}, children={self.children}, props={self.props}"


class ParentNode(HTMLNode):
    def __init__(self, tag: str, children: list["HTMLNode"], props: dict[str, str] | None = None) -> None:
        super().__init__(tag, None, children, props)

    def to_html(self) -> str:
        if self.tag is None:
            raise ValueError("All parent nodes must have a tag")
        if self.children is None:
            raise ValueError("All parent nodes must have at least one child")
        ch = [i.to_html() for i in self.children]
        return f"<{self.tag}{self.props_to_html()}>{''.join(ch)}</{self.tag}>"


class LeafNode(HTMLNode):
    def __init__(self, tag: str | None, value: str, props: dict[str, str] | None=None) -> None:
        super().__init__(tag, value, None, props)

    def to_html(self):
        if self.value is None:
            raise ValueError("All leaf nodes must have a value")
        if self.tag is None:
            return self.value
        return f"<{self.tag}{self.props_to_html()}>{self.value}</{self.tag}>"

    def __repr__(self) -> str:
        return f"LeadNode(tag={self.tag}, value={self.value}, props={self.props}"
