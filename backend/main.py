import asyncio
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from controllers.document_controller import router as dc_controller
from controllers.library_controller import router as lb_controller
from controllers.app_controller import router as app_controller
from pathlib import Path
from contextlib import asynccontextmanager
from services.database import registry
from services import outbox_worker

BASE_DIR = Path(__file__).resolve().parent
LIB_DIR = BASE_DIR / "libraries"
STATIC_DIR = BASE_DIR / "static"

@asynccontextmanager
async def lifespan(app: FastAPI):
    registry.initialise(LIB_DIR)
    print("Databases loaded:", registry.list_databases())
    worker_task = asyncio.create_task(outbox_worker.run(registry))
    yield
    worker_task.cancel()
    registry.databases.clear()

app = FastAPI(lifespan=lifespan)

app_controller.include_router(dc_controller, prefix="/document")
app_controller.include_router(lb_controller, prefix="/library")
app.include_router(app_controller)

app.mount("/assets", StaticFiles(directory=STATIC_DIR / "assets"), name="assets")

@app.get("/")
async def serve_index():
    return FileResponse(STATIC_DIR / "index.html")


@app.get("/{full_path:path}")
async def serve_spa(full_path: str):
    return FileResponse(STATIC_DIR / "index.html")