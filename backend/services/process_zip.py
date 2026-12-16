# import tempfile
# from pathlib import Path
# import zipfile

# def process_zip(zip_path):
#     imported = 0
#     failed = 0

#     with tempfile.TemporaryDirectory() as temp_dir:
#         extraction_dir = Path(temp_dir)

#         with zipfile.ZipFile(zip_path, "r") as archive:
#             archive.extractall(extraction_dir)

#             files = []

#             files.extend(extraction_dir.rglob("*.md"))

from backend.utils.parser import parse_document

parsed_doc = parse_document('./react.dev/src/content/learn/add-react-to-an-existing-project.md')