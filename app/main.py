from fastapi import FastAPI
from app.api.routes.documents import router as documents_router
from app.api.routes.health import router as health_router
from app.core.config import settings
from app.core.logging import logger
from app.core.middleware import log_requests_middleware

app = FastAPI(title="DocMind")
app.include_router(documents_router, prefix="/documents", tags=["Documents"])
app.include_router(health_router, prefix="/health", tags=["Health"])

# 挂载中间件（行车记录仪启动）
app.middleware("http")(log_requests_middleware)


@app.on_event("startup")
async def startup_event():
    logger.info("DocMind 网站正在启动...")


@app.get("/config")
def get_config():
    return {
        "message": "配置读取成功！",
        "current_model": settings.LLM_MODEL,
    }
