from enum import Enum
from typing import Annotated
from uuid import uuid4

from fastapi import APIRouter, File, Form, HTTPException, UploadFile
from pathlib import Path

from fastapi.responses import HTMLResponse

from services.document_service import get_all_docs, get_doc_with_id, upload
from services.fts_service import search as fts_search
from services.database import registry

router = APIRouter()


class UploadMode(str, Enum):
    """
    Enumeration for document upload modes.

    CREATE: Creates a new database for the upload
    EXISTING: Adds documents to an existing database
    """

    CREATE = "create"
    EXISTING = "existing"


@router.post("/upload")
async def upload_docs(
    file: Annotated[UploadFile, File()],
    mode: Annotated[UploadMode, Form()],
    database_name: Annotated[str, Form()]
):
    """
    Upload a ZIP file containing Markdown documents to a database.

    Handles document import from ZIP archives. Can create a new database
    or add to an existing one based on the mode parameter.

    Params:
        file: UploadFile -> the ZIP file containing Markdown documents
        mode: UploadMode -> whether to 'create' new DB or use 'existing'
        database_name: str -> name of the target database

    Returns:
        dict: Upload result with message, database name, mode, and import stats

    Raises:
        HTTPException 400: If the file is not a ZIP
        HTTPException 404: If the database is not found (existing mode)
        HTTPException 409: If the database already exists (create mode)
    """
    if not file.filename or not file.filename.lower().endswith(".zip"):
        raise HTTPException(400, "ZIP files only")

    if not file.filename or not file.filename.lower().endswith(".zip"):
        raise HTTPException(400, "ZIP files only")

    if mode == UploadMode.EXISTING:
        try:
            db = registry.get(database_name)
        except KeyError:
            raise HTTPException(404, "Database not found")

    elif mode == UploadMode.CREATE:
        try:
            db = registry.create(database_name)
        except ValueError as e:
            raise HTTPException(409, str(e))

    upload_dir = Path("./.tmp/uploads")
    upload_dir.mkdir(parents=True, exist_ok=True)
    zip_path = upload_dir / f"{uuid4().hex}.zip"

    try:
        with open(zip_path, "wb") as buffer:
            while contents := await file.read(1024 * 1024):
                buffer.write(contents)

        result = upload(zip_path, db)

        return {
            "message": "Upload successful",
            "database": db.name,
            "mode": mode.value,
            "result": result
        }

    finally:
        zip_path.unlink(missing_ok=True)


@router.get("/{database}")
async def get_docs(database: str):
    """
    Retrieve a list of all documents in a database.

    Params:
        database: str -> the name of the database

    Returns:
        list[dict]: list of documents with id and title

    Raises:
        HTTPException 404: If the database is not found
    """
    try:
        db = registry.get(database)
    except KeyError:
        raise HTTPException(404, "Database not found")

    return get_all_docs(db)


@router.get("/{database}/search")
async def search_docs(database: str, q: str):
    """
    Search documents in a database using full-text search.

    Params:
        database: str -> the name of the database
        q: str -> search query string

    Returns:
        list[dict]: matched documents with id, title, and snippet

    Raises:
        HTTPException 400: If the query is empty or malformed
        HTTPException 404: If the database is not found
    """
    try:
        db = registry.get(database)
    except KeyError:
        raise HTTPException(404, "Database not found")

    try:
        return fts_search(db, q)
    except ValueError as e:
        raise HTTPException(400, str(e))
    except RuntimeError as e:
        raise HTTPException(400, str(e))


@router.get("/{database}/{id}", response_class=HTMLResponse)
async def get_doc(database: str, id: int):
    """
    Retrieve a specific document by ID and return its HTML content.

    Params:
        database: str -> the name of the database
        id: int -> the document's unique identifier

    Returns:
        HTMLResponse: The document's HTML content

    Raises:
        HTTPException 404: If the database or document is not found
    """
    try:
        db = registry.get(database)
    except KeyError:
        raise HTTPException(404, "Database not found")

    return get_doc_with_id(db, id)
