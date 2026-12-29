from contextlib import asynccontextmanager

import uvicorn
from fastapi import FastAPI

from app.core.config import settings
from app.core.logging import configure_logging,get_logger


# 日志配置
configure_logging(settings.logging.level)
# 获取日志记录器
logger = get_logger(__name__)

# 生命周期管理（预留） 钩子函数
@asynccontextmanager
async def lifespan(app: FastAPI):
    logger.info(f"【{settings.app.name}】应用启动中...")
    from app.infra.database import check_database, close_database
    try:
        await check_database()
        yield
    finally:
        logger.info("应用关闭中... ")
        await close_database()




# 初始化FastAPI
app = FastAPI(
    title=settings.app.name,
    debug=settings.app.debug,
    lifespan=lifespan,
)

from app.modules.product.router import router as product_router
app.include_router(product_router)


#测试接口

@app.get("/healthy",summary="健康检测接口")
# async的作用是允许函数在执行过程中暂停，
# 以便在等待I/O操作（如网络请求、数据库查询等）完成时释放事件循环，从而提高应用程序的并发性能和响应能力。
async def healthy() -> dict[str, str]:
    logger.info("健康检测接口被调用")
    return {"status": "ok"}


if __name__ == '__main__':
    uvicorn.run(
        "app.main:app",
        host=settings.app.host,
        port=settings.app.port,
        reload=False
    )