from sqlalchemy.orm import Session
from repositories.category import CategoryRepository

from schemas.category import CategorieRead, CategoryCreate, CategoryUpdate


class CategoryService:
    def __init__(self, db: Session):
        self.category_reository = CategoryRepository(db)
        self.db = db

    async def get_list(self) -> CategorieRead:
        list_categories = await self.category_reository.get_all_category()
        return [CategorieRead(id = category.id, name= category.name) for category in list_categories]


    async def create_category(self, payload: CategoryCreate) -> CategorieRead:
        new_category = await self.category_reository.create_category(payload.name)
        await self.db.commit()
        return CategorieRead(id=new_category.id, name=new_category.name)

    async def updata_category(self, category_id: str, category_updata: CategoryUpdate):
        category = await self.category_reository.get_by_id(category_id=category_id)
        if category_updata.name is not None:
            category.name = category_updata.name 
        await self.db.commit()
        return category

    async def delete_category(self, category_id: str):
        category = await self.category_reository.get_by_id(category_id=category_id)
        await self.category_reository.delete_category(category)
        await self.db.commit()
        
                              
