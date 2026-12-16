from dataclasses import dataclass

@dataclass
class ParsedDocument:
    title: str
    html: str
    compressed_html: bytes
    # search_text: str