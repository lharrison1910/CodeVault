from repository.Repo import Repo
from utils.process_zip import unzip
from pathlib import Path
from utils.parser import decompress_html, parse_document


def upload(zip_path: Path, db: Repo) -> dict:
    """
    Process and import documents from a ZIP file into a database.

    Extracts the ZIP, finds all Markdown files, parses them, and
    stores the results in the provided database.

    Params:
        zip_path: Path -> path to the ZIP file to process
        db: Repo -> the database repository to store documents

    Returns:
        dict: Upload result with message, database name, and count of imported documents
    """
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


def get_all_docs(db: Repo) -> list[dict]:
    """
    Retrieve all documents from a database.

    Params:
        db: Repo -> the database repository to query

    Returns:
        list[dict]: list of documents with id and title
    """
    return db.get()


def get_doc_with_id(db: Repo, id: int) -> str | None:
    """
    Retrieve a specific document by ID and return its decompressed HTML.

    Params:
        db: Repo -> the database repository to query
        id: int -> the document's unique identifier

    Returns:
        str | None -> the document's HTML content, or None if not found
    """
    doc = db.get_with_id(id)

    if doc:
        return decompress_html(doc["compressed_html"])
