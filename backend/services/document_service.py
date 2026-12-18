from repository import Repo
from utils.process_zip import unzip
from pathlib import Path
from utils.parser import decompress_html, parse_document

def upload(zip_path:Path, db:Repo):

    extracted_path = unzip(zip_path)

    count = 0

    for file_path in extracted_path.rglob("*"):

        if not file_path.is_file():
            continue

        if file_path.suffix.lower() not in (".md", ".mdx"):
            continue

        parsed_document = parse_document(file_path)

        db.post(parsed_document)

        count += 1

    return {
        "message": "Documents imported successfully",
        "database": db.name,
        "documents_imported": count
    }

def get_all_docs(db:Repo):
    return db.get()


def get_doc_with_id(db:Repo, id:int):
    doc = db.get_with_id(id)

    if doc:
        return decompress_html(doc["compressed_html"])
