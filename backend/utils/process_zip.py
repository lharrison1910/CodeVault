from pathlib import Path
import zipfile

from utils.parser import parse_document


def unzip(zip_path: Path) -> Path:
    """
    Extracts a ZIP file to a temporary directory.

    Extracts the contents of the provided ZIP file to a persistent
    temporary directory (.tmp/storage) for further processing.

    Params:
        zip_path: Path -> the path to the ZIP file to extract

    Returns:
        Path -> the path to the directory containing extracted files
    """
    temp_dir = Path("./.tmp/storage").resolve()
    temp_dir.mkdir(parents=True, exist_ok=True)

    with zipfile.ZipFile(zip_path) as z:
        z.extractall(temp_dir)

    return temp_dir