# -*- coding: utf-8 -*-
"""异步客户端端到端集成测试（Mock Server 场景）。
"""
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
import asyncio
import types
import json
from unittest.mock import AsyncMock, patch
import pytest

from alipay.aop.api.AlipayClientConfig import AlipayClientConfig
from alipay.aop.api.AlipayAsyncClient import AlipayAsyncClient
from alipay.aop.api.request.AlipayTradePayRequest import AlipayTradePayRequest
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
            self.get = AsyncMock()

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
    c.max_retries = 3
    return c


def build_mock_response(method, data):
    """构建标准的 mock 响应格式。"""
    response_key = method.replace('.', '_') + '_response'
    mock_body = {
        response_key: data,
        'sign': 'mock_sign_123'
    }
    return json.dumps(mock_body, ensure_ascii=False).encode('utf-8')


class TestAsyncIntegrationE2E:
    """异步客户端端到端集成测试。"""
    
    @pytest.mark.asyncio
    async def test_full_flow_pay_and_query(self, config):
        """测试完整流程：支付 -> 查询（Mock Server）。"""
        with patch('httpx2.AsyncClient') as mock_client_cls:
            mock_http = AsyncMock()
            
            # 设置第一次响应 (支付)
            resp1 = AsyncMock()
            resp1.status_code = 200
            resp1.content = build_mock_response('alipay.trade.pay', {
                'code': '10000',
                'msg': 'Success',
                'out_trade_no': '20240101001',
                'trade_no': '2024010122001444520000123456',
                'total_amount': '0.01'
            })
            
            # 设置第二次响应 (查询)
            resp2 = AsyncMock()
            resp2.status_code = 200
            resp2.content = build_mock_response('alipay.trade.query', {
                'code': '10000',
                'msg': 'Success',
                'out_trade_no': '20240101001',
                'trade_no': '2024010122001444520000123456',
                'trade_status': 'TRADE_SUCCESS'
            })
            
            mock_http.post.side_effect = [resp1, resp2]
            mock_client_cls.return_value = mock_http
            
            async with AlipayAsyncClient(config) as client:
                client._AlipayAsyncClient__http = mock_http
                client._AlipayAsyncClient__config.skip_sign = True
                
                # 1. 发起支付
                pay_req = AlipayTradePayRequest()
                pay_req.biz_content = {
                    'out_trade_no': '20240101001',
                    'total_amount': '0.01',
                    'subject': '测试商品',
                    'auth_code': '287634438256643944'
                }
                pay_req.method = 'alipay.trade.pay'
                
                pay_resp_str = await client.execute(pay_req)
                pay_resp = json.loads(pay_resp_str)
                assert pay_resp['code'] == '10000'
                assert pay_resp['out_trade_no'] == '20240101001'
                
                # 2. 查询交易状态
                query_req = AlipayTradeQueryRequest()
                query_req.biz_content = {
                    'out_trade_no': '20240101001'
                }
                query_req.method = 'alipay.trade.query'
                
                query_resp_str = await client.execute(query_req)
                query_resp = json.loads(query_resp_str)
                assert query_resp['code'] == '10000'
                assert query_resp['trade_status'] == 'TRADE_SUCCESS'
                
                # 验证请求发送次数
                assert mock_http.post.call_count == 2

    @pytest.mark.asyncio
    async def test_multiple_concurrent_requests(self, config):
        """测试并发请求处理能力。"""
        with patch('httpx2.AsyncClient') as mock_client_cls:
            mock_http = AsyncMock()
            # 设置响应
            common_resp = AsyncMock()
            common_resp.status_code = 200
            common_resp.content = build_mock_response('alipay.trade.query', {
                'code': '10000',
                'msg': 'Success',
                'trade_status': 'TRADE_SUCCESS'
            })
            mock_http.post.return_value = common_resp
            
            mock_client_cls.return_value = mock_http
            
            async with AlipayAsyncClient(config) as client:
                client._AlipayAsyncClient__http = mock_http
                client._AlipayAsyncClient__config.skip_sign = True
                
                # 并发发起 5 个查询请求
                tasks = []
                for i in range(5):
                    req = AlipayTradeQueryRequest()
                    req.biz_content = {'out_trade_no': f'order_{i:03d}'}
                    req.method = 'alipay.trade.query'
                    tasks.append(client.execute(req))
                
                results_str = await asyncio.gather(*tasks)
                
                # 验证所有请求成功
                assert len(results_str) == 5
                for result_str in results_str:
                    result = json.loads(result_str)
                    assert result['code'] == '10000'
                
                assert mock_http.post.call_count == 5


class TestAsyncRetryE2E:
    """异步客户端重试机制端到端测试。"""
    
    @pytest.mark.asyncio
    async def test_retry_with_backoff(self, config):
        """测试带指数退避的重试逻辑。"""
        responses = []
        
        # 前2次失败，第3次成功
        responses.append(ConnectionError('Connection refused'))
        responses.append(ConnectionError('Connection refused'))
        
        success_resp = AsyncMock()
        success_resp.status_code = 200
        success_resp.content = build_mock_response('alipay.trade.query', {
            'code': '10000',
            'msg': 'Success'
        })
        responses.append(success_resp)
        
        with patch('httpx2.AsyncClient') as mock_client_cls:
            mock_http = AsyncMock()
            mock_http.post.side_effect = responses
            mock_client_cls.return_value = mock_http
            
            async with AlipayAsyncClient(config) as client:
                client._AlipayAsyncClient__http = mock_http
                client._AlipayAsyncClient__config.skip_sign = True
                client._AlipayAsyncClient__config.max_retries = 3
                
                req = AlipayTradeQueryRequest()
                req.biz_content = {'out_trade_no': 'test_001'}
                req.method = 'alipay.trade.query'
                
                result_str = await client.execute(req)
                result = json.loads(result_str)
                
                # 验证重试了，总共3次调用
                assert mock_http.post.call_count == 3
                assert result['code'] == '10000'
