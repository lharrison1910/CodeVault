from backend.models.ParsedDocuments import ParsedDocument
from markdown import markdown
import re
import zstandard as zstd




compressor = zstd.ZstdCompressor(level=6)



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
    lines = []

    for line in md_string.splitlines():
        line.rstrip()
        lines.append(line)

    return "\n".join(lines)

def get_html(md_string:str):


    content = normalise_whitespace(md_string)

    return content


def compress_html(html:str):

    blob = compressor.compress(
        html.encode()
    )

    return blob

def parse_document(file_Path: str):
    with open(file_Path,'r') as f:
        markdown_string = f.read()

    title = get_title(markdown_string)

    html = markdown(markdown_string)

    compressed_html = compress_html(html)


    return ParsedDocument(
        title=title,
        html=html,
        compressed_html=compressed_html
    )

