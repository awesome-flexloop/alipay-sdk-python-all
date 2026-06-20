# -*- coding: utf-8 -*-
"""测试 DefaultAlipayClient 核心逻辑。"""
import datetime

from alipay.aop.api.DefaultAlipayClient import DefaultAlipayClient
from alipay.aop.api.AlipayClientConfig import AlipayClientConfig
from alipay.aop.api.constant.ParamConstants import *
from alipay.aop.api.util.CommonUtils import has_value


class TestClientConfig:
    """测试客户端配置。"""

    def test_default_values(self):
        config = AlipayClientConfig()
        assert config.sign_type == 'RSA2'
        assert config.server_url == "https://openapi.alipay.com/gateway.do"
        assert config.charset == 'utf-8'
        assert config.format == 'json'
        assert config.timeout == 15
        assert config.max_retries == 3
        assert config.skip_sign == False

    def test_sandbox_url(self):
        config = AlipayClientConfig(sandbox_debug=True)
        assert config.server_url == "https://openapi.alipaydev.com/gateway.do"

    def test_custom_values(self):
        config = AlipayClientConfig()
        config.app_id = "202100000001"
        config.sign_type = "RSA2"
        config.app_private_key = "private"
        config.alipay_public_key = "public"
        config.server_url = "https://custom.api.com/gateway"
        config.timeout = 30
        config.max_retries = 5
        assert config.app_id == "202100000001"
        assert config.timeout == 30
        assert config.max_retries == 5
        assert config.server_url == "https://custom.api.com/gateway"


class TestHasValue:
    """测试 has_value 工具函数。"""

    def test_has_value_true(self):
        assert has_value({"key": "val"}, "key")

    def test_has_value_false_missing(self):
        assert not has_value({"key": "val"}, "other")

    def test_has_value_false_none_value(self):
        assert not has_value({"key": None}, "key")

    def test_has_value_false_empty_value(self):
        assert not has_value({"key": ""}, "key")

    def test_has_value_false_none_dict(self):
        assert not has_value(None, "key")


class TestClientInit:
    """测试客户端初始化。"""

    def test_create_client(self):
        config = AlipayClientConfig()
        config.app_id = "202100000001"
        config.app_private_key = "test"
        config.alipay_public_key = "test"
        client = DefaultAlipayClient(config)
        assert client is not None


class TestCommonParams:
    """测试公共参数提取。"""

    def test_common_params_keys(self):
        """COMMON_PARAM_KEYS 应包含所有标准公共参数。"""
        expected = {"app_id", "method", "format", "charset", "sign_type",
                    "sign", "encrypt_type", "timestamp", "version",
                    "notify_url", "return_url", "auth_token", "app_auth_token"}
        assert COMMON_PARAM_KEYS == expected
