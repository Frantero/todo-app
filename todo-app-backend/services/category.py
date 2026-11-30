from sqlalchemy.orm import Session
from repositories.category import CategoryRepository
from cache.reds import Cache
from schemas.category import CategorieRead, CategoryCreate, CategoryUpdate

from core.config import settings


key_cache = settings.redis.key_cache.category

class CategoryService:
    def __init__(self, db: Session):
        self.category_reository = CategoryRepository(db)
        self.cache = Cache()
        self.db = db

    async def get_list(self) -> CategorieRead:
        if (categories := self.cache.get_cache(key_cache)) is not None:
            return [CategorieRead(id=category["id"], name=category["name"]) for category in categories]

        
        list_object_categories = await self.category_reository.get_all_category()
        categories_read = [CategorieRead(id = category.id, name= category.name) for category in list_object_categories]
        category_for_cache = [i.model_dump() for i in categories_read]
        await self.cache.add_cache(key_cache, category_for_cache)
        return categories_read


    async def create_category(self, payload: CategoryCreate) -> CategorieRead:
        await self.cache.delete_cache(key_cache)
        new_category = await self.category_reository.create_category(payload.name)
        await self.db.commit()
        return CategorieRead(id=new_category.id, name=new_category.name)

    async def updata_category(self, category_id: str, category_updata: CategoryUpdate):
        await self.cache.delete_cache(key_cache)
        category = await self.category_reository.get_by_id(category_id=category_id)
        if category_updata.name is not None:
            category.name = category_updata.name 
        await self.db.commit()
        return category

    async def delete_category(self, category_id: str):
        category = await self.category_reository.get_by_id(category_id=category_id)
        await self.category_reository.delete_category(category)
        await self.db.commit()
        
                              
