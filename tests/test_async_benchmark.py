# -*- coding: utf-8 -*-
"""
AlipayAsyncClient 性能基准测试
"""
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
import types
import asyncio
from unittest.mock import AsyncMock, patch

import pytest

from alipay.aop.api.AlipayClientConfig import AlipayClientConfig
from alipay.aop.api.AlipayAsyncClient import AlipayAsyncClient
from alipay.aop.api.request.AlipayTradeQueryRequest import AlipayTradeQueryRequest


@pytest.fixture(autouse=True)
def fake_httpx2(monkeypatch):
    """为单元测试注入 httpx2 兼容桩，避免测试环境必须安装 httpx2。"""
    class HTTPError(Exception):
        pass

    class Timeout:
        def __init__(self, value):
            self.value = value

    class Limits:
        def __init__(self, max_keepalive_connections=None, max_connections=None):
            self.max_keepalive_connections = max_keepalive_connections
            self.max_connections = max_connections

    class AsyncClient:
        def __init__(self, *args, **kwargs):
            self.post = AsyncMock()

        async def aclose(self):
            pass

    module = types.SimpleNamespace(
        AsyncClient=AsyncClient,
        Timeout=Timeout,
        Limits=Limits,
        HTTPError=HTTPError,
    )
    monkeypatch.setitem(sys.modules, "httpx2", module)


@pytest.fixture
def config():
    """创建测试配置"""
    cfg = AlipayClientConfig()
    cfg.app_id = "202100000001"
    cfg.app_private_key = "test_private"
    cfg.alipay_public_key = "test_public"
    cfg.server_url = "https://openapi.alipay.com/gateway.do"
    cfg.timeout = 10
    cfg.max_retries = 3
    cfg.skip_sign = True
    return cfg


@pytest.fixture
def mock_response():
    """创建 mock 响应"""
    mock_resp = AsyncMock()
    mock_resp.status_code = 200
    mock_resp.content = b'{"alipay_trade_query_response":{"code":"10000","msg":"Success"},"sign":"mock_sign"}'
    return mock_resp


@pytest.fixture
def mock_request():
    """创建测试请求"""
    req = AlipayTradeQueryRequest()
    req.biz_content = {"out_trade_no": "test_order_12345"}
    req.method = "alipay.trade.query"
    return req


def run_async_coro(coro):
    """同步运行协程的包装函数"""
    loop = asyncio.get_event_loop()
    return loop.run_until_complete(coro)


@pytest.mark.benchmark(group="async-client-basic", min_rounds=10)
def test_benchmark_single_request(benchmark, config, mock_response, mock_request):
    """测试单个请求执行的性能"""
    async def setup_and_execute():
        with patch('httpx2.AsyncClient') as mock_client_cls:
            mock_http = AsyncMock()
            mock_http.post.return_value = mock_response
            mock_client_cls.return_value = mock_http
            
            async with AlipayAsyncClient(config) as client:
                client._AlipayAsyncClient__http = mock_http
                client._AlipayAsyncClient__config.skip_sign = True
                result = await client.execute(mock_request)
                return result
    
    def sync_run():
        return run_async_coro(setup_and_execute())
    
    benchmark(sync_run)


@pytest.mark.benchmark(group="async-client-concurrent", min_rounds=5)
def test_benchmark_concurrent_requests(benchmark, config, mock_response, mock_request):
    """测试并发 5 个请求的性能"""
    async def setup_and_execute():
        with patch('httpx2.AsyncClient') as mock_client_cls:
            mock_http = AsyncMock()
            mock_http.post.return_value = mock_response
            mock_client_cls.return_value = mock_http
            
            async with AlipayAsyncClient(config) as client:
                client._AlipayAsyncClient__http = mock_http
                client._AlipayAsyncClient__config.skip_sign = True
                
                tasks = []
                for _ in range(5):
                    tasks.append(client.execute(mock_request))
                
                results = await asyncio.gather(*tasks)
                return results
    
    def sync_run():
        return run_async_coro(setup_and_execute())
    
    benchmark(sync_run)


@pytest.mark.benchmark(group="async-client-retry", min_rounds=5)
def test_benchmark_with_retry(benchmark, config, mock_request):
    """测试带重试的请求性能（前两次失败，第三次成功）"""
    async def setup_and_execute():
        attempt_count = 0
        
        async def mock_post_side_effect(url, content=None, **kwargs):
            nonlocal attempt_count
            attempt_count += 1
            
            mock_resp = AsyncMock()
            
            if attempt_count < 3:
                raise ConnectionError("Connection refused")
            
            mock_resp.status_code = 200
            mock_resp.content = b'{"alipay_trade_query_response":{"code":"10000","msg":"Success"},"sign":"mock_sign"}'
            
            return mock_resp
        
        with patch('httpx2.AsyncClient') as mock_client_cls:
            mock_http = AsyncMock()
            mock_http.post.side_effect = mock_post_side_effect
            mock_client_cls.return_value = mock_http
            
            async with AlipayAsyncClient(config) as client:
                client._AlipayAsyncClient__http = mock_http
                client._AlipayAsyncClient__config.skip_sign = True
                client._AlipayAsyncClient__config.max_retries = 3
                
                result = await client.execute(mock_request)
                return result
    
    def sync_run():
        return run_async_coro(setup_and_execute())
    
    benchmark(sync_run)
