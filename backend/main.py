from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from controllers.document_controller import router as dc_controller
from controllers.library_controller import router as lb_controller
from pathlib import Path
from contextlib import asynccontextmanager
from services.database import registry

BASE_DIR = Path(__file__).resolve().parent
DATABASE_DIR = BASE_DIR / "db"
STATIC_DIR = BASE_DIR / "static"



@asynccontextmanager
async def lifespan(app: FastAPI):
    registry.initialise(DATABASE_DIR)
    print("Databases loaded:", registry.list_databases())
    yield
    registry.databases.clear()

app.include_router(dc_controller, prefix="/documents")
app.include_router(lb_controller, prefix="/library")

app = FastAPI(lifespan=lifespan)

app.include_router(dc_controller, prefix="/documents")
app.include_router(lb_controller, prefix="/library")



@app.get("/health")
async def health():
    """
    Health check endpoint for monitoring service availability.

    Returns:
        dict: A health status message
    """
    return {"message": "Good"}


# Serve Vite's built assets
app.mount("/assets", StaticFiles(directory=STATIC_DIR / "assets"), name="assets")

# SPA catch-all — must be last
@app.get("/{full_path:path}")
async def serve_spa(full_path: str):
    return FileResponse(STATIC_DIR / "index.html")
