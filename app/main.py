from fastapi import FastAPI
from app.core.config import settings

app = FastAPI(title="DocMind")

@app.get("/health")
def health():
    return {"status": "ok"}

# 新增这个接口，用来验证配置读取成功
@app.get("/config")
def get_config():
    return {
        "message": "配置读取成功！",
        "current_model": settings.LLM_MODEL,
        "database": settings.DATABASE_URL
    }