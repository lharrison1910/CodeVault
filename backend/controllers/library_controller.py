from fastapi import APIRouter
from typing import Annotated
from services.database import registry

router = APIRouter()


@router.get("/", response_model=list[str])
async def get_libraries() -> list[str]:
    """
    Retrieve a list of all available database libraries.

    Returns:
        list[str] -> list of database names (library names)
    """
    libraries = registry.list_databases()

    return libraries
