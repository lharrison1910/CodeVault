from pathlib import Path

from models.ParsedDocuments import ParsedDocument
from markdown import markdown
import re
import zstandard as zstd

compressor = zstd.ZstdCompressor(level=6)
decompressor = zstd.ZstdDecompressor()


def get_title(md_string:str):
    match =  re.search(
        r'^title:\s*["\']?(.*?)["\']?$',
        md_string,
        re.MULTILINE
    )


    if not match:
        match = re.search(
            r'^#\s+(.+)$',
            md_string,
                re.MULTILINE
        )


    if match:
        return match.group(1).strip()
    else:
        return       

def normalise_whitespace(md_string:str):
    """
    Removes whitespaces from string

    Params:
        md_string: str -> the md file as a string
    
    Returns:
        LiteralString
    """
    lines = []

    for line in md_string.splitlines():
        line = line.rstrip()
        lines.append(line)

    return "\n".join(lines)

def compress_html(html:str):

    blob = compressor.compress(
        html.encode()
    )

    return blob

def decompress_html(compressed_html):
    html = decompressor.decompress(compressed_html).decode("utf-8")
    return html

def parse_document(file_path: Path):
    with open(file_path, "r", encoding="utf-8") as f:
        markdown_string = f.read()

    title = get_title(markdown_string)

    if not title:
        title = file_path.stem

    normalised_md = normalise_whitespace(markdown_string)

    html = markdown(normalised_md)

    compressed_html = compress_html(html)

    return ParsedDocument(
        title=title,
        html=html,
        compressed_html=compressed_html
    )

