from pathlib import Path

from models.ParsedDocuments import ParsedDocument
from markdown import markdown
from bs4 import BeautifulSoup
import re
import zstandard as zstd

compressor = zstd.ZstdCompressor(level=6)
decompressor = zstd.ZstdDecompressor()


def get_title(md_string: str) -> str | None:
    """
    Extracts the title from a Markdown string.

    First attempts to find a title in the Markdown frontmatter (YAML format).
    If not found, falls back to searching for an H1 heading (# Title).

    Params:
        md_string: str -> the Markdown file as a string

    Returns:
        str | None -> the extracted title with whitespace removed, or None if not found
    """
    match = re.search(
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
        return None       

def normalise_whitespace(md_string: str) -> str:
    """
    Removes trailing whitespace from each line in a Markdown string.

    Params:
        md_string: str -> the Markdown file as a string

    Returns:
        str -> the normalized Markdown string with trailing whitespace removed
    """
    lines = []

    for line in md_string.splitlines():
        line = line.rstrip()
        lines.append(line)

    return "\n".join(lines)

def compress_html(html: str) -> bytes:
    """
    Compresses HTML content using Zstandard compression.

    Params:
        html: str -> the HTML string to compress

    Returns:
        bytes -> the compressed HTML data
    """
    blob = compressor.compress(
        html.encode()
    )

    return blob

def decompress_html(compressed_html: bytes) -> str:
    """
    Decompresses Zstandard-compressed HTML content.

    Params:
        compressed_html: bytes -> the compressed HTML data

    Returns:
        str -> the decompressed HTML string
    """
    html = decompressor.decompress(compressed_html).decode("utf-8")
    return html

def extract_body_text(html: str) -> str:
    """
    Strip HTML tags and return plain text for FTS indexing.

    Params:
        html: str -> HTML content

    Returns:
        str -> plain text with whitespace normalised
    """
    return BeautifulSoup(html, "html.parser").get_text(separator=" ", strip=True)


def parse_document(file_path: Path) -> ParsedDocument:
    """
    Parses a Markdown file and converts it to a ParsedDocument.

    Reads the Markdown file, extracts the title, normalizes whitespace,
    converts to HTML, and compresses the result.

    Params:
        file_path: Path -> the path to the Markdown file

    Returns:
        ParsedDocument -> a document object containing the title, raw HTML,
                          and compressed HTML
    """
    with open(file_path, "r", encoding="utf-8") as f:
        markdown_string = f.read()

    title = get_title(markdown_string)

    if not title:
        title = file_path.stem

    normalised_md = normalise_whitespace(markdown_string)

    html = markdown(normalised_md)

    compressed_html = compress_html(html)
    body_text = extract_body_text(html)

    return ParsedDocument(
        title=title,
        html=html,
        compressed_html=compressed_html,
        body_text=body_text
    )

