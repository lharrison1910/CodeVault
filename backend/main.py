from fastapi import FastAPI, HTTPException, UploadFile
from backend.services.database import initialise
from backend.repository.Repo import Repo


# app = FastAPI()

# @app.get("/")
# async def root():
#     return {"message": "Hello World"}


# app.post("/api/ingest")
# async def import_docs(file: UploadFile):

    # if not file.filename.endswith(".zip"):
    #     raise HTTPException(status_code=400, detail="Zip files only")

    # zip_path = "./.temp/uploads"

    # with open(zip_path, "wb") as buffer:
    #     contents = await file.read()
    #     buffer.write(contents)

    # return {"message": "Upload successful", "file": file.filename}


initialise()
react_repo = Repo('react')