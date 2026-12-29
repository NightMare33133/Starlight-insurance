from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from .models import Product

class ProductRepository:

    #构造函数
    def __init__(self, session: AsyncSession):
        self.session = session

    # None = None是默认值的意思
    async def query_by_category(self, category: str | None = None)-> list[Product]:
        # 1.动态条件
        # 1.1 产品必须是上架的产品
        conditions = [Product.status == 'active']
        # 1.2 如果category不为空，增加分类查询条件
        if category:
            conditions.append(Product.category == category)

        # Select * from "products" where status = 'active' AND category = 'medical'
        # order by id asc
        result = await self.session.execute(
            select(Product)
            .where(*conditions)
            .order_by(Product.id.asc())
        )
        return result.scalars().all()