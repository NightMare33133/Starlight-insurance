from fastapi import APIRouter
from fastapi.params import Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.infra.database import get_session
from app.modules.product.schemas import ProductResponse
from app.modules.product.service import ProductService

router = APIRouter(prefix="/api/v1/products", tags=["产品管理相关接口"])

@router.get("", response_model=list[ProductResponse], summary="获取产品列表")
async def list_products(
        category: str | None = None,
        session: AsyncSession = Depends(get_session)
) -> list[ProductResponse]:
    # 1.创建Service
    service = ProductService(session)
    # 2.执行查询
    return await service.list_products(category)


