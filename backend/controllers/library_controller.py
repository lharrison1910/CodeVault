from fastapi import APIRouter
from services.database import registry

router = APIRouter()

@router.get("/")
async def get_libraries():
    libraries = registry.list_databases()

    return libraries
