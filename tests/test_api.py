from fastapi.testclient import TestClient

from app.core.config import settings
from app.main import app

# 创建一个测试客户端，用来模拟浏览器发请求
client = TestClient(app)


# 第一道题：测试 /health 接口是不是正常的
def test_health_status():
    response = client.get("/health")
    assert response.status_code == 200


def test_health_body():
    response = client.get("/health")
    # 检查返回的 JSON 里，status 是不是等于 ok
    assert response.json() == {"status": "ok"}


# 第二道题：测试配置有没有成功加载
def test_config_model():
    # 检查能不能从 .env 里读到模型名字，而且不能为空
    assert settings.LLM_MODEL is not None
    assert len(settings.LLM_MODEL) > 0


# 第三道题：测试一个不存在的网址，是不是能正确报 404
def test_not_found():
    response = client.get("/this-does-not-exist")
    assert response.status_code == 404
