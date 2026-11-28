from sqlalchemy import select
from sqlalchemy.orm import Session

from models.category import Category 



class CategoryRepository:
    def __init__(self, db: Session):
        self.db = db

    async def get_all_category(self) -> list[Category] :
        result = await self.db.scalars(select(Category))
        return result.all()

    async def get_by_id(self, category_id: str) -> Category:
        return await self.db.get(Category, category_id)

    async def create_category(self, title: str) -> Category:
        new_category = Category(name = title)
        self.db.add(new_category)
        return new_category

    async def delete_category(self, category: Category) -> None:
        await self.db.delete(category)


    