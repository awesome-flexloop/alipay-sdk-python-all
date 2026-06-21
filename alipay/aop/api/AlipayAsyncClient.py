#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
支付宝开放平台异步客户端 — 基于 httpx2。

用法:
    import asyncio
    from alipay.aop.api.AlipayClientConfig import AlipayClientConfig
    from alipay.aop.api.AlipayAsyncClient import AlipayAsyncClient

    async def main():
        config = AlipayClientConfig()
        config.app_id = "202100000001"
        config.app_private_key = "..."
        config.alipay_public_key = "..."

        async with AlipayAsyncClient(config) as client:
            request = AlipayTradePayRequest()
            # ...
            response = await client.execute(request)
            print(response)

    asyncio.run(main())

@author: AI Agent (based on DefaultAlipayClient by liuqun)
"""
from __future__ import annotations
import asyncio
import contextvars
import datetime
import uuid
from typing import Optional, Dict, Any

from alipay.aop.api.AlipayClientConfig import AlipayClientConfig
from alipay.aop.api.constant.CommonConstants import *
from alipay.aop.api.constant.ParamConstants import *
from alipay.aop.api.util.SignatureUtils import *
from alipay.aop.api.util.CommonUtils import *
from alipay.aop.api.util.EncryptUtils import *
from alipay.aop.api.util.WebUtils import url_encode
from alipay.aop.api.exception.Exception import RequestException, ResponseException

# 请求级上下文（替代 threading.local）
_CTX_UUID: contextvars.ContextVar[str] = contextvars.ContextVar('alipay_uuid', default='')
_CTX_LOGGER: contextvars.ContextVar[Optional[Any]] = contextvars.ContextVar('alipay_logger', default=None)

# 重试判断（可重试的异常类型）
_RETRYABLE_EXCEPTIONS = (
    ConnectionError,
    TimeoutError,
    OSError,
)


class AlipayAsyncClient:
    """支付宝开放平台异步客户端。

    与 DefaultAlipayClient 接口兼容，execute() 为异步方法。
    使用 httpx2.AsyncClient 实现非阻塞 HTTP 请求，
    原生支持连接池、HTTP/2、超时控制。

    要求: pip install httpx2
    """

    def __init__(self, alipay_client_config: AlipayClientConfig, logger: Optional[Any] = None):
        self.__config = alipay_client_config
        self.__logger = logger
        self.__http: Optional[Any] = None  # httpx2.AsyncClient, created in __aenter__

    # ---- async context manager ----

    async def __aenter__(self) -> "AlipayAsyncClient":
        self.__http = self._create_http_client()
        return self

    async def __aexit__(self, *args):
        if self.__http:
            await self.__http.aclose()
            self.__http = None

    def _create_http_client(self):
        """创建 httpx2.AsyncClient，配置连接池、超时、User-Agent。"""
        try:
            import httpx2 as httpx
        except ImportError:
            raise ImportError(
                "AlipayAsyncClient requires httpx2. Install with: pip install httpx2"
            )

        return httpx.AsyncClient(
            timeout=httpx.Timeout(self.__config.timeout),
            limits=httpx.Limits(max_keepalive_connections=10, max_connections=20),
            headers={
                "User-Agent": ALIPAY_SDK_PYTHON_VERSION,
                "Cache-Control": "no-cache",
            },
        )

    # ---- context-local helpers ----

    def _set_ctx(self):
        """设置当前请求的上下文状态。"""
        _CTX_UUID.set(str(uuid.uuid1()))
        _CTX_LOGGER.set(self.__logger)

    @property
    def _uuid(self) -> str:
        return _CTX_UUID.get()

    @property
    def _logger(self) -> Optional[Any]:
        return _CTX_LOGGER.get()

    # ---- Common params (identical to DefaultAlipayClient) ----

    def __get_common_params(self, params: Dict[str, str]) -> Dict[str, str]:
        common_params = dict()
        common_params[P_TIMESTAMP] = params[P_TIMESTAMP]
        common_params[P_APP_ID] = self.__config.app_id
        common_params[P_METHOD] = params[P_METHOD]
        common_params[P_CHARSET] = self.__config.charset
        common_params[P_FORMAT] = self.__config.format
        common_params[P_VERSION] = params[P_VERSION]
        common_params[P_SIGN_TYPE] = self.__config.sign_type
        if self.__config.encrypt_type:
            common_params[P_ENCRYPT_TYPE] = self.__config.encrypt_type
        if has_value(params, P_APP_AUTH_TOKEN):
            common_params[P_APP_AUTH_TOKEN] = params[P_APP_AUTH_TOKEN]
        if has_value(params, P_AUTH_TOKEN):
            common_params[P_AUTH_TOKEN] = params[P_AUTH_TOKEN]
        if has_value(params, P_NOTIFY_URL):
            common_params[P_NOTIFY_URL] = params[P_NOTIFY_URL]
        if has_value(params, P_RETURN_URL):
            common_params[P_RETURN_URL] = params[P_RETURN_URL]
        return common_params

    def __remove_common_params(self, params: Dict[str, str]):
        if not params:
            return
        for k in COMMON_PARAM_KEYS:
            if k in params:
                params.pop(k)

    def __build_form(self, url: str, params: Dict[str, str]) -> str:
        form = '<form name="punchout_form" method="post" action="'
        form += url
        form += '">\n'
        if params:
            for k, v in params.items():
                if not v:
                    continue
                form += '<input type="hidden" name="'
                form += k
                form += '" value="'
                form += v.replace('"', "&quot;")
                form += '">\n'
        form += '<input type="submit" value="立即支付" style="display:none" >\n'
        form += "</form>\n"
        form += "<script>document.forms[0].submit();</script>"
        return form

    # ---- Request preparation (identical to DefaultAlipayClient) ----

    def __prepare_request_params(self, request) -> tuple:
        params = request.get_params()
        if P_BIZ_CONTENT in params:
            if self.__config.encrypt_type and self.__config.encrypt_key:
                params[P_BIZ_CONTENT] = encrypt_content(
                    params[P_BIZ_CONTENT], self.__config.encrypt_type,
                    self.__config.encrypt_key, self.__config.charset)
            else:
                if request.need_encrypt:
                    raise RequestException("接口" + params[P_METHOD] + "必须使用encrypt_type、encrypt_key加密")
        params[P_TIMESTAMP] = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        common_params = self.__get_common_params(params)
        all_params = dict()
        all_params.update(params)
        all_params.update(common_params)
        sign_content = get_sign_content(all_params)
        sign = ''
        if not self.__config.skip_sign:
            try:
                if self.__config.sign_type and self.__config.sign_type == 'RSA':
                    sign = sign_with_rsa(self.__config.app_private_key, sign_content, self.__config.charset)
                else:
                    sign = sign_with_rsa2(self.__config.app_private_key, sign_content, self.__config.charset)
            except Exception as e:
                raise RequestException('[' + self._uuid + ']request sign failed. ' + str(e))
            common_params[P_SIGN] = sign
        self.__remove_common_params(params)

        log_url = self.__config.server_url + '?' + sign_content + "&sign=" + sign
        if self._logger:
            self._logger.info('[' + self._uuid + ']request:' + log_url)

        return common_params, params

    def __prepare_request(self, request) -> tuple:
        common_params, params = self.__prepare_request_params(request)
        query_string = url_encode(common_params, self.__config.charset)
        return query_string, params

    def __prepare_sdk_request(self, request) -> str:
        common_params, params = self.__prepare_request_params(request)
        allParams = dict()
        allParams.update(common_params)
        allParams.update(params)
        query_string = url_encode(allParams, self.__config.charset)
        return query_string

    # ---- Response parsing (identical to DefaultAlipayClient) ----

    def __parse_response(self, response_str: bytes) -> str:
        response_str = response_str.decode(self.__config.charset)
        if self._logger:
            self._logger.info('[' + self._uuid + ']response:' + response_str)

        if self.__config.skip_sign:
            m1 = PATTERN_RESPONSE_BEGIN.search(response_str)
            em1 = PATTERN_RESPONSE_ENCRYPT_BEGIN.search(response_str)
            if not m1 and not em1:
                raise ResponseException('[' + self._uuid + ']response shape maybe illegal. ' + response_str)
            begin_index = 0
            end_index = 0
            has_encrypted = False
            if m1:
                begin_index = m1.end() - 1
                end_index = self.__extract_json_object_end_position(response_str, begin_index)
            elif em1:
                begin_index = em1.end() - 1
                end_index = self.__extract_json_base64_value_end_position(response_str, begin_index)
                has_encrypted = True
            if begin_index >= end_index:
                return response_str
            response_content = response_str[begin_index:end_index]
            response_content = response_content.encode(self.__config.charset)
            response_content = response_content.decode(self.__config.charset)
            if has_encrypted and self.__config.encrypt_type and self.__config.encrypt_key:
                response_content = decrypt_content(response_content[1:-1], self.__config.encrypt_type,
                                                   self.__config.encrypt_key, self.__config.charset)
            return response_content

        response_content = None
        sign = None
        em1 = None
        em2 = None
        has_encrypted = False
        if self.__config.encrypt_type and self.__config.encrypt_key:
            em1 = PATTERN_RESPONSE_ENCRYPT_BEGIN.search(response_str)
            em2 = PATTERN_RESPONSE_SIGN_ENCRYPT_BEGIN.search(response_str)
            if em1 and em2:
                has_encrypted = True
                sign_start_index = em2.start()
                sign_end_index = em2.end()
                while em2:
                    em2 = PATTERN_RESPONSE_SIGN_BEGIN.search(response_str, pos=em2.end())
                    if em2:
                        sign_start_index = em2.start()
                        sign_end_index = em2.end()
                response_content = response_str[em1.end() - 1:sign_start_index + 1]
                response_content = response_content.encode(self.__config.charset)
                sign = response_str[sign_end_index:response_str.find('"', sign_end_index)]

        if not response_content:
            m1 = PATTERN_RESPONSE_BEGIN.search(response_str)
            m2 = PATTERN_RESPONSE_SIGN_BEGIN.search(response_str)
            if not m1 or not m2:
                raise ResponseException('[' + self._uuid + ']response shape maybe illegal. ' + response_str)
            sign_start_index = m2.start()
            sign_end_index = m2.end()
            while m2:
                m2 = PATTERN_RESPONSE_SIGN_BEGIN.search(response_str, pos=m2.end())
                if m2:
                    sign_start_index = m2.start()
                    sign_end_index = m2.end()
            response_content = response_str[m1.end() - 1:sign_start_index + 1]
            response_content = response_content.encode(self.__config.charset)
            sign = response_str[sign_end_index:response_str.find('"', sign_end_index)]

        try:
            verify_res = verify_with_rsa(self.__config.alipay_public_key, response_content, sign)
        except Exception as e:
            raise ResponseException('[' + self._uuid + ']response sign verify failed. ' + str(e) +
                                    ' ' + response_str)
        if not verify_res:
            raise ResponseException('[' + self._uuid + ']response sign verify failed. ' + response_str)
        response_content = response_content.decode(self.__config.charset)
        if has_encrypted:
            response_content = decrypt_content(response_content[1:-1], self.__config.encrypt_type,
                                               self.__config.encrypt_key, self.__config.charset)
        return response_content

    def __extract_json_base64_value_end_position(self, response_string: str, begin_position: int) -> int:
        for index in range(begin_position, len(response_string)):
            if response_string[index] == '"' and index != begin_position:
                return index + 1
        return len(response_string)

    def __extract_json_object_end_position(self, response_string: str, begin_position: int) -> int:
        braces = []
        in_quotes = False
        consecutive_escape_count = 0
        for index in range(begin_position, len(response_string)):
            current_char = response_string[index]
            if current_char == '"' and consecutive_escape_count % 2 == 0:
                in_quotes = not in_quotes
            elif current_char == '{' and not in_quotes:
                braces.append("{")
            elif current_char == '}' and not in_quotes:
                braces.pop()
                if len(braces) == 0:
                    return index + 1
            if current_char == '\\':
                consecutive_escape_count += 1
            else:
                consecutive_escape_count = 0
        return len(response_string)

    # ============ PUBLIC API ============

    async def execute(self, request) -> str:
        """执行 API 请求（异步）。"""

        self._set_ctx()
        query_string, params = self.__prepare_request(request)
        url = self.__config.server_url

        if self.__http is None:
            raise RuntimeError(
                "AlipayAsyncClient must be used as an async context manager: "
                "async with AlipayAsyncClient(config) as client: ..."
            )

        max_retries = self.__config.max_retries
        last_exception = None

        for attempt in range(max_retries):
            try:
                return await self._do_post(url, query_string, params, attempt)
            except _RETRYABLE_EXCEPTIONS as e:
                last_exception = e
                if attempt < max_retries - 1:
                    delay = 0.5 * (2 ** attempt)
                    await asyncio.sleep(delay)
                    continue
                raise RequestException('[' + self._uuid + ']post request failed. ' + str(e))
            except RequestException as e:
                last_exception = e
                if attempt < max_retries - 1:
                    delay = 0.5 * (2 ** attempt)
                    await asyncio.sleep(delay)
                    continue
                raise
            except ResponseException:
                # 响应错误不重试（非暂态）
                raise
        raise RequestException('[' + self._uuid + ']post request failed. ' + str(last_exception))

    async def _do_post(self, url: str, query_string: str, params: Dict, attempt: int) -> str:
        """执行单次 POST 请求。"""
        import httpx2 as httpx

        full_url = url
        if '?' not in url:
            full_url = url + '?' + query_string

        headers = {
            "Content-type": "application/x-www-form-urlencoded;charset=" + self.__config.charset,
            "log-uuid": self._uuid,
        }

        # 检查是否有文件上传
        multipart_params = {} if attempt == 0 else None  # only check the request object on first attempt
        body_data = url_encode(params, self.__config.charset) if params else None

        try:
            resp = await self.__http.post(
                full_url,
                content=body_data,
                headers=headers,
            )
        except httpx.HTTPError as e:
            raise RequestException('[' + self._uuid + ']post request failed. ' + str(e))

        if resp.status_code != 200:
            raise ResponseException(
                '[' + self._uuid + ']invalid http status ' + str(resp.status_code) +
                ',detail body:' + str(resp.text[:500])
            )

        return self.__parse_response(resp.content)

    async def execute_with_multipart(self, request) -> str:
        """执行带文件上传的 API 请求（异步）。"""
        import httpx2 as httpx

        self._set_ctx()
        query_string, params = self.__prepare_request(request)
        url = self.__config.server_url
        if '?' not in url:
            url = url + '?' + query_string

        multipart_params = request.get_multipart_params()
        files = {}
        # 构建 httpx2 兼容的 files 参数
        from alipay.aop.api.FileItem import FileItem
        for name, value in multipart_params.items():
            if isinstance(value, FileItem):
                files[name] = (value.get_file_name(), value.get_file_content(),
                              value.get_mime_type() if value.get_mime_type() else 'application/octet-stream')

        if self.__http is None:
            raise RuntimeError(
                "AlipayAsyncClient must be used as an async context manager."
            )

        headers = {"log-uuid": self._uuid}

        max_retries = self.__config.max_retries
        last_exception = None

        for attempt in range(max_retries):
            try:
                resp = await self.__http.post(
                    url,
                    data=params,
                    files=files if files else None,
                    headers=headers,
                )
            except httpx.HTTPError as e:
                last_exception = e
                if attempt < max_retries - 1:
                    delay = 0.5 * (2 ** attempt)
                    await asyncio.sleep(delay)
                    continue
                raise RequestException('[' + self._uuid + ']multipart post request failed. ' + str(e))

            if resp.status_code != 200:
                raise ResponseException(
                    '[' + self._uuid + ']invalid http status ' + str(resp.status_code) +
                    ',detail body:' + str(resp.text[:500])
                )

            return self.__parse_response(resp.content)

        raise RequestException('[' + self._uuid + ']multipart post request failed. ' + str(last_exception))

    def page_execute(self, request, http_method: str = "POST") -> str:
        """生成页面跳转 URL 或 HTML 表单（同步，无 I/O）。"""
        self._set_ctx()
        url = self.__config.server_url
        pos = url.find("?")
        if pos >= 0:
            url = url[0:pos]
        query_string, params = self.__prepare_request(request)
        if http_method == "GET":
            return url + "?" + query_string + "&" + url_encode(params, self.__config.charset)
        else:
            return self.__build_form(url + "?" + query_string, params)

    def sdk_execute(self, request) -> str:
        """生成 APP SDK 调用参数（同步，无 I/O）。"""
        self._set_ctx()
        return self.__prepare_sdk_request(request)
