import logging
import sys

def setup_logging():
    # 创建一个格式化器，规定日志长什么样
    # 格式：时间 - 级别 - 消息
    log_format = "%(asctime)s - %(levelname)s - %(message)s"
    
    # 配置根日志记录器
    logging.basicConfig(
        level=logging.INFO,  # 记录 INFO 及以上级别（INFO, WARNING, ERROR）
        format=log_format,
        handlers=[
            logging.StreamHandler(sys.stdout) # 把日志直接打印到黑窗口控制台
        ]
    )
    
    # 返回一个叫 docmind 的日志对象供别处使用
    return logging.getLogger("docmind")

# 实例化
logger = setup_logging()