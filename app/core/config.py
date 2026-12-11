from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    # 定义你要读取的变量名和类型
    DATABASE_URL: str
    REDIS_URL: str
    LLM_API_KEY: str
    LLM_MODEL: str

    # 告诉它去读根目录下的 .env 文件
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")


# 实例化一个对象，以后代码里直接用 settings.LLM_MODEL 就能拿到值
settings = Settings()
