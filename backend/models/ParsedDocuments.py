from dataclasses import dataclass


@dataclass
class ParsedDocument:
    """
    Represents a Markdown document that has been parsed and converted.

    Stores the document's title, generated HTML content, and a compressed
    version of the HTML for efficient storage.

    Attributes:
        title: str -> the document title
        html: str -> the generated HTML content
        compressed_html: bytes -> Zstandard-compressed HTML for storage
        # search_text: str -> (reserved for future full-text search content)
    """

    title: str
    html: str
    compressed_html: bytes
    # search_text: str
