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
    """
    Manages the application lifecycle, handling startup and shutdown events.

    On startup: initializes the database registry and loads all existing databases.
    On shutdown: clears all database connections from the registry.

    Params:
        app: FastAPI -> the FastAPI application instance

    Yields:
        None
    """
    registry.initialise(DATABASE_DIR)

    print("Databases loaded:", registry.list_databases())

    yield

    registry.databases.clear()

app.include_router(dc_controller, prefix="/documents")
app.include_router(lb_controller, prefix="/library")

app = FastAPI(lifespan=lifespan)

# Include API routers with their respective URL prefixes
app.include_router(dc_controller, prefix="/documents")
app.include_router(lb_controller, prefix="/library")


@app.get("/")
async def root():
    """
    Root endpoint that returns a welcome message.

    Returns:
        dict: A simple welcome message
    """
    return {"message": "Hello World"}


@app.get("/health")
async def health():
    """
    Health check endpoint for monitoring service availability.

    Returns:
        dict: A health status message
    """
    return {"message": "Good"}
