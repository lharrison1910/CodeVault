from dataclasses import dataclass
from pathlib import Path
from typing import Optional

import re
import zlib

from bs4 import BeautifulSoup
from markdown import markdown


@dataclass
class ParsedDocument:
    title: str
    source_path: str
    html: str
    compressed_html: bytes
    search_text: str


def extract_title(content: str,file_path: Path) -> str:
    """
    Extract title from:
    1. Frontmatter
    2. First H1 heading
    3. Filename
    """

    match = re.search(
        r'^title:\s*["\']?(.*?)["\']?$',
        content,
        re.MULTILINE)

    if match:
        return match.group(1).strip()

    match = re.search(
        r'^#\s+(.+)$',
        content,
        re.MULTILINE
    )

    if match:
        return match.group(1).strip()

    return file_path.stem


def extract_frontmatter(
    content: str
) -> Optional[str]:

    match = re.match(
        r'^---\s*\n(.*?)\n---',
        content,
        re.DOTALL
    )

    if not match:
        return None

    return match.group(1)


def remove_frontmatter(
    content: str
) -> str:

    return re.sub(
        r'^---\s*\n.*?\n---\s*',
        '',
        content,
        flags=re.DOTALL
    )


def remove_imports_exports(
    content: str
) -> str:
    """
    Remove MDX imports and exports.
    """

    filtered = []

    for line in content.splitlines():

        stripped = line.strip()

        if stripped.startswith("import "):
            continue

        if stripped.startswith("export "):
            continue

        filtered.append(line)

    return "\n".join(filtered)


def remove_jsx_components(
    content: str
) -> str:
    """
    Remove JSX / MDX tags.

    Examples:

    <Intro>
    </Intro>

    <Sandpack />

    <CodeBlock language="js">
    """

    content = re.sub(
        r'<[A-Z][^>]*\/>',
        '',
        content
    )

    content = re.sub(
        r'</?[A-Z][^>]*>',
        '',
        content
    )

    return content


def remove_html_comments(
    content: str
) -> str:

    return re.sub(
        r'<!--.*?-->',
        '',
        content,
        flags=re.DOTALL
    )


def normalise_whitespace(
    content: str
) -> str:

    lines = []

    for line in content.splitlines():

        line = line.rstrip()

        lines.append(line)

    return "\n".join(lines)


def clean_mdx(
    content: str
) -> str:

    content = remove_frontmatter(content)

    content = remove_imports_exports(content)

    content = removets(content)

    content = remove_jsx_components(content)

    content = normalise_whitespace(content)

    return content


def convert_to_html(
    markdown_content: str
) -> str:

    return markdown(
        markdown_content,
        extensions=[
            "tables",
            "fenced_code",
            "toc"
        ]
    )


def extract_search_text(
    html: str
) -> str:

    soup = BeautifulSoup(
        html,
        "html.parser"
    )

    text = soup.get_text(
        separator=" ",
        strip=True
    )

    text = re.sub(
        r"\s+",
        " ",
        text
    )

    return text


def compress_html(
    html: str
) -> bytes:

    return zlib.compress(
        html.encode("utf-8"),
        level=9
    )


def parse_document(
    file_path: Path
) -> ParsedDocument:

    raw_content = file_path.read_text(
        encoding="utf-8"
    )

    title = extract_title(
        raw_content,
        file_path
    )

    cleaned_content = clean_mdx(
        raw_content
    )

    html = convert_to_html(
        cleaned_content
    )

    search_text = extract_search_text(
        html
    )

    compressed_html = compress_html(
        html
    )

    return ParsedDocument(
        title=title,
        source_path=str(file_path),
        html=html,
        compressed_html=compressed_html,
        search_text=search_text
    )


def decompress_html(
    compressed_html: bytes
) -> str:

    return zlib.decompress(
        compressed_html
    ).decode("utf-8")