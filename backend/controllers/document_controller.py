from enum import Enum
from typing import Annotated
from uuid import uuid4

from fastapi import APIRouter, File, Form, HTTPException, UploadFile
from pathlib import Path

from fastapi.responses import HTMLResponse

from services.document_service import get_all_docs, get_doc_with_id, upload
from services.database import registry

router = APIRouter()

class UploadMode(str, Enum):
    CREATE = "create"
    EXISTING = "existing"

@router.post("/upload")
async def upload_docs(
    file: Annotated[UploadFile, File()],
    mode: Annotated[UploadMode, Form()],
    database_name: Annotated[str, Form()]
    ):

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
async def get_docs(database:str):
    try:
        db = registry.get(database)
    except KeyError:
        raise HTTPException(404, "Database not found")

    return get_all_docs(db)

@router.get("/{database}/{id}", response_class=HTMLResponse)
async def get_doc(database:str, id:int):
    try:
        db = registry.get(database)
    except KeyError:
        raise HTTPException(404, "Database not found")

    return get_doc_with_id(db, id)