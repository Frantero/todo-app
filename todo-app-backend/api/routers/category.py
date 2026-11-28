from fastapi import APIRouter, Depends

from api.dependense import get_category_service, api

from services.category import CategoryService

from schemas.category import (
    CategorieRead,
    CategoryUpdate,
    CategoryCreate    
)


router = APIRouter(prefix=api.prefix.category, tags=api.tags.category)


@router.get("")
async def get_list_categories(category_service: CategoryService = Depends(get_category_service)) -> list[CategorieRead]:
    return await category_service.get_list()

@router.post("")
async def create_category(payload: CategoryCreate, category_service: CategoryService = Depends(get_category_service)) -> CategorieRead:
    return await category_service.create_category(payload)

@router.patch("/{category_id}")
async def updata_category(category_id: str, payload: CategoryUpdate, category_service: CategoryService = Depends(get_category_service)) -> CategorieRead:
    return await category_service.updata_category(category_id, payload)

@router.delete("/{category_id}")
async def dalete_category(category_id: str, category_service: CategoryService = Depends(get_category_service)) -> None:
    return await category_service.delete_category(category_id)
