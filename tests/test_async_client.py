# -*- coding: utf-8 -*-
"""测试 AlipayAsyncClient。"""
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
import asyncio
import types
from unittest.mock import AsyncMock
import pytest

from alipay.aop.api.AlipayClientConfig import AlipayClientConfig
from alipay.aop.api.AlipayAsyncClient import AlipayAsyncClient
from alipay.aop.api.constant.ParamConstants import *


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
    """创建测试用客户端配置。"""
    c = AlipayClientConfig()
    c.app_id = "202100000001"
    c.app_private_key = "test_private"
    c.alipay_public_key = "test_public"
    c.server_url = "https://openapi.alipay.com/gateway.do"
    c.timeout = 10
    c.max_retries = 2
    return c


class TestAsyncClientInit:
    """测试异步客户端初始化。"""

    @pytest.mark.asyncio
    async def test_context_manager(self, config):
        async with AlipayAsyncClient(config) as client:
            assert client is not None

    @pytest.mark.asyncio
    async def test_without_context_manager_raises(self, config):
        config.skip_sign = True
        from alipay.aop.api.request.AlipayTradePayRequest import AlipayTradePayRequest

        client = AlipayAsyncClient(config)
        req = AlipayTradePayRequest()
        req.biz_content = {"test": True}
        with pytest.raises(RuntimeError, match="async context manager"):
            await client.execute(req)


class TestPageExecute:
    """测试 page_execute（同步方法）。"""

    def test_page_execute_post(self, config):
        async def _run():
            async with AlipayAsyncClient(config) as client:
                return client.page_execute.__wrapped__(client, "POST")
        # page_execute is sync, no need for await
        pass

    def test_page_execute_returns_html_form(self, config):
        from alipay.aop.api.request.AlipayTradeWapPayRequest import AlipayTradeWapPayRequest

        config.skip_sign = True
        client = AlipayAsyncClient(config)
        client._AlipayAsyncClient__http = "mock"  # 绕过 context manager
        req = AlipayTradeWapPayRequest()
        req.biz_content = {"out_trade_no":"001","total_amount":"0.01","subject":"test"}
        req.method = "alipay.trade.wap.pay"
        req.version = "1.0"
        req.notify_url = "https://example.com/notify"

        result = client.page_execute(req, "POST")
        assert "<form" in result
        assert "punchout_form" in result
        assert "alipay.trade.wap.pay" in result

    def test_page_execute_get_returns_url(self, config):
        from alipay.aop.api.request.AlipayTradeWapPayRequest import AlipayTradeWapPayRequest

        config.skip_sign = True
        client = AlipayAsyncClient(config)
        client._AlipayAsyncClient__http = "mock"
        req = AlipayTradeWapPayRequest()
        req.biz_content = {"out_trade_no":"002","total_amount":"0.01","subject":"test"}
        req.method = "alipay.trade.wap.pay"
        req.version = "1.0"

        result = client.page_execute(req, "GET")
        assert result.startswith("https://openapi.alipay.com/gateway.do?")
        assert "alipay.trade.wap.pay" in result


class TestSdkExecute:
    """测试 sdk_execute。"""

    def test_sdk_execute(self, config):
        from alipay.aop.api.request.AlipayTradeAppPayRequest import AlipayTradeAppPayRequest

        config.skip_sign = True
        client = AlipayAsyncClient(config)
        client._AlipayAsyncClient__http = "mock"
        req = AlipayTradeAppPayRequest()
        req.biz_content = {"out_trade_no":"003","total_amount":"0.01","subject":"test"}
        req.method = "alipay.trade.app.pay"
        req.version = "1.0"

        result = client.sdk_execute(req)
        assert "alipay.trade.app.pay" in result
        assert "app_id=202100000001" in result


class TestExecuteWithMock:
    """Mock httpx2 测试 execute 核心逻辑。"""

    @pytest.mark.asyncio
    async def test_execute_success(self, config):
        from unittest.mock import AsyncMock, patch
        from alipay.aop.api.request.AlipayTradePayRequest import AlipayTradePayRequest

        req = AlipayTradePayRequest()
        req.biz_content = {"out_trade_no":"004","total_amount":"0.01","subject":"test"}
        req.method = "alipay.trade.pay"
        req.version = "1.0"

        mock_response = '{"alipay_trade_pay_response":{"code":"10000","msg":"Success"},"sign":"mock_sign"}'

        with patch('httpx2.AsyncClient') as mock_client_cls:
            mock_http = AsyncMock()
            mock_resp = AsyncMock()
            mock_resp.status_code = 200
            mock_resp.content = mock_response.encode('utf-8')
            mock_http.post.return_value = mock_resp
            mock_client_cls.return_value = mock_http

            async with AlipayAsyncClient(config) as client:
                client._AlipayAsyncClient__http = mock_http
                client._AlipayAsyncClient__config.skip_sign = True  # 跳过验签
                result = await client.execute(req)
                assert 'code' in result and '10000' in result

    @pytest.mark.asyncio
    async def test_execute_http_error(self, config):
        from unittest.mock import AsyncMock, patch
        from alipay.aop.api.request.AlipayTradePayRequest import AlipayTradePayRequest

        req = AlipayTradePayRequest()
        req.biz_content = {"out_trade_no":"005","total_amount":"0.01","subject":"test"}
        req.method = "alipay.trade.pay"
        req.version = "1.0"

        mock_http = AsyncMock()
        mock_resp = AsyncMock()
        mock_resp.status_code = 502
        mock_resp.text = "Bad Gateway"
        mock_http.post.return_value = mock_resp

        config.max_retries = 1  # 不重试

        async with AlipayAsyncClient(config) as client:
            client._AlipayAsyncClient__http = mock_http
            with pytest.raises(Exception):  # ResponseException
                await client.execute(req)

    @pytest.mark.asyncio
    async def test_execute_retry_on_connection_error(self, config):
        from unittest.mock import AsyncMock
        from alipay.aop.api.request.AlipayTradePayRequest import AlipayTradePayRequest
        from alipay.aop.api.exception.Exception import RequestException

        req = AlipayTradePayRequest()
        req.biz_content = {"out_trade_no":"006","total_amount":"0.01","subject":"test"}
        req.method = "alipay.trade.pay"
        req.version = "1.0"

        mock_http = AsyncMock()
        # 前2次失败，第3次成功
        mock_resp_ok = AsyncMock()
        mock_resp_ok.status_code = 200
        mock_resp_ok.content = b'{"alipay_trade_pay_response":{"code":"10000","msg":"Success"},"sign":"mock_sign"}'

        mock_http.post.side_effect = [
            ConnectionError("refused"),
            ConnectionError("refused"),
            mock_resp_ok,
        ]

        config.max_retries = 3
        config.skip_sign = True

        async with AlipayAsyncClient(config) as client:
            client._AlipayAsyncClient__http = mock_http
            client._AlipayAsyncClient__config.skip_sign = True
            result = await client.execute(req)
            assert '10000' in result
            assert mock_http.post.call_count == 3  # 确认重试了

    @pytest.mark.asyncio
    async def test_execute_exhausts_retries(self, config):
        from unittest.mock import AsyncMock
        from alipay.aop.api.request.AlipayTradePayRequest import AlipayTradePayRequest
        from alipay.aop.api.exception.Exception import RequestException

        req = AlipayTradePayRequest()
        req.biz_content = {"out_trade_no":"007","total_amount":"0.01","subject":"test"}
        req.method = "alipay.trade.pay"
        req.version = "1.0"

        mock_http = AsyncMock()
        mock_http.post.side_effect = [ConnectionError("fail"), ConnectionError("fail")]

        config.skip_sign = True
        config.max_retries = 2

        async with AlipayAsyncClient(config) as client:
            client._AlipayAsyncClient__http = mock_http
            with pytest.raises(RequestException):
                await client.execute(req)
            assert mock_http.post.call_count == 2


class TestContextVars:
    """测试 contextvars 上下文隔离。"""

    @pytest.mark.asyncio
    async def test_uuid_is_set(self, config):
        async with AlipayAsyncClient(config) as client:
            from alipay.aop.api.request.AlipayTradePayRequest import AlipayTradePayRequest
            from unittest.mock import AsyncMock
            mock_http = AsyncMock()
            mock_resp = AsyncMock()
            mock_resp.status_code = 200
            mock_resp.content = b'{"alipay_trade_pay_response":{"code":"10000","msg":"Success"},"sign":"mock_sign"}'
            mock_http.post.return_value = mock_resp
            client._AlipayAsyncClient__http = mock_http
            client._AlipayAsyncClient__config.skip_sign = True

            req = AlipayTradePayRequest()
            req.biz_content = {"test": True}
            req.method = "alipay.trade.pay"
            req.version = "1.0"

            await client.execute(req)
            uuid_val = client._uuid
            assert uuid_val and len(uuid_val) > 10


class TestPrepareRequest:
    """测试请求参数准备。"""

    def test_prepare_request_params(self, config):
        from alipay.aop.api.request.AlipayTradePayRequest import AlipayTradePayRequest

        config.skip_sign = True
        req = AlipayTradePayRequest()
        req.biz_content = {"out_trade_no":"008","total_amount":"0.01","subject":"test"}
        req.method = "alipay.trade.pay"
        req.version = "1.0"

        client = AlipayAsyncClient(config)
        client._set_ctx()
        common, params = client._AlipayAsyncClient__prepare_request_params(req)

        assert common['app_id'] == '202100000001'
        assert common['method'] == 'alipay.trade.pay'
        assert common['version'] == '1.0'
        assert common['charset'] == 'utf-8'
        assert common['format'] == 'json'
        assert 'sign' not in common  # skip_sign=True
        assert 'biz_content' in params
        assert 'method' not in params  # 应被移到 common_params
