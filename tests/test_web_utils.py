# -*- coding: utf-8 -*-
"""测试 WebUtils 工具函数。"""
import json

from alipay.aop.api.util.WebUtils import url_encode, MultiPartForm


class TestUrlEncode:
    """测试 URL 编码。"""

    def test_basic(self):
        params = {"a": "1", "b": "2"}
        result = url_encode(params, "utf-8")
        assert "a=1" in result
        assert "b=2" in result

    def test_special_chars(self):
        params = {"name": "张三"}
        result = url_encode(params, "utf-8")
        assert "name=" in result
        # 中文字符应被编码
        assert "%" in result

    def test_non_string_value(self):
        params = {"data": {"k": "v"}}
        result = url_encode(params, "utf-8")
        # 应转为 JSON 并编码
        assert "%" in result
        assert "data=" in result

    def test_empty(self):
        result = url_encode({}, "utf-8")
        assert result == ""


class TestMultiPartForm:
    """测试 Multipart 表单构建。"""

    def test_content_type(self):
        form = MultiPartForm()
        ct = form.get_content_type()
        assert ct.startswith("multipart/form-data; boundary=")
        assert "ALIPAY_SDK_PYTHON_BOUNDARY" in ct

    def test_add_field(self):
        form = MultiPartForm()
        form.add_field("key", "value")
        body = form.build_body()
        assert b"key" in body
        assert b"value" in body

    def test_add_field_non_string(self):
        form = MultiPartForm()
        form.add_field("data", {"k": "v"})
        body = form.build_body()
        assert b'"k"' in body or b'k' in body

    def test_add_file(self):
        form = MultiPartForm(charset='utf-8')
        form.add_file("file", "test.txt", b"hello world")
        body = form.build_body()
        assert b"test.txt" in body
        assert b"hello world" in body

    def test_boundary_in_body(self):
        form = MultiPartForm()
        form.add_field("x", "1")
        body = form.build_body()
        assert b"ALIPAY_SDK_PYTHON_BOUNDARY" in body
        # 结尾标记
        assert b"ALIPAY_SDK_PYTHON_BOUNDARY--" in body

    def test_multiple_fields_and_files(self):
        form = MultiPartForm()
        form.add_field("a", "1")
        form.add_field("b", "2")
        form.add_file("f1", "a.txt", b"AAA")
        form.add_file("f2", "b.txt", b"BBB")
        body = form.build_body()
        assert b"a" in body
        assert b"b\"\r\n" in body or b"b\n" in body
        assert b"a.txt" in body
        assert b"b.txt" in body


class TestRetryDetection:
    """测试重试判断逻辑。"""

    def test_request_exception_is_retryable(self):
        from alipay.aop.api.util.WebUtils import _is_retryable
        from alipay.aop.api.exception.Exception import RequestException
        assert _is_retryable(RequestException("test"))

    def test_response_exception_is_retryable(self):
        from alipay.aop.api.util.WebUtils import _is_retryable
        from alipay.aop.api.exception.Exception import ResponseException
        assert _is_retryable(ResponseException("test"))

    def test_connection_error_is_retryable(self):
        from alipay.aop.api.util.WebUtils import _is_retryable
        assert _is_retryable(ConnectionError())

    def test_value_error_is_not_retryable(self):
        from alipay.aop.api.util.WebUtils import _is_retryable
        assert not _is_retryable(ValueError("test"))
