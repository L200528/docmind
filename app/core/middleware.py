import time
from fastapi import Request
from app.core.logging import logger

async def log_requests_middleware(request: Request, call_next):
    # 1. 记录请求开始的时间
    start_time = time.perf_counter()
    
    # 2. 让请求继续往下走（去执行你的接口）
    response = await call_next(request)
    
    # 3. 计算请求结束的时间
    process_time = time.perf_counter() - start_time
    
    # 4. 计算耗时（毫秒），保留两位小数
    process_time_ms = round(process_time * 1000, 2)
    
    # 5. 打印日志：请求方法 (如 GET)  路径 (如 /health)  状态码 (如 200)  耗时
    logger.info(
        f"{request.method} {request.url.path} "
        f"- Status: {response.status_code} - {process_time_ms}ms"
    )
    
    # 6. 把结果返回给用户
    return response