from fastapi import FastAPI
from controllers.document_controller import router as dc_controller
from controllers.library_controller import router as lb_controller
from pathlib import Path
from contextlib import asynccontextmanager
from services.database import registry

BASE_DIR = Path(__file__).resolve().parent
DATABASE_DIR = BASE_DIR / "db"

@asynccontextmanager
async def lifespan(app: FastAPI):

    registry.initialise(DATABASE_DIR)

    print("Databases loaded:", registry.list_databases())

    yield

    registry.databases.clear()


app = FastAPI(lifespan=lifespan)


app.include_router(dc_controller, prefix="/documents")
app.include_router(lb_controller, prefix="/library")

@app.get("/")
async def root():
    return {"message": "Hello World"}

@app.get("/health")
async def health():
    return {"message": "Good"}
