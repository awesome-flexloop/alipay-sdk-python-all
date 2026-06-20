#!/usr/bin/env python3
# -*- coding: utf-8 -*-
'''
Created on 2017-12-20

@author: liuqun
'''
import json
import itertools
import mimetypes
import os
import threading
import time
import http.client as httplib
import urllib.parse as urlparse
from urllib.parse import quote_plus

from alipay.aop.api.FileItem import FileItem
from alipay.aop.api.constant.CommonConstants import *
from alipay.aop.api.exception.Exception import *

# ---- 连接池（线程本地） ----
_CONNECTION_POOL = threading.local()

def _init_pool():
    if not hasattr(_CONNECTION_POOL, 'connections'):
        _CONNECTION_POOL.connections = {}

def _get_pooled_connection(host, port, timeout):
    """获取或创建一个线程本地的持久 HTTP 连接。"""
    _init_pool()
    key = (host, port)
    conn = _CONNECTION_POOL.connections.get(key)
    if conn is None:
        conn = httplib.HTTPSConnection(host=host, port=port, timeout=timeout)
        conn.connect()
        _CONNECTION_POOL.connections[key] = conn
    elif conn.sock is None:
        try:
            conn.connect()
        except Exception:
            conn = httplib.HTTPSConnection(host=host, port=port, timeout=timeout)
            conn.connect()
            _CONNECTION_POOL.connections[key] = conn
    return conn

def _close_pooled_connections():
    """关闭当前线程的所有池化连接。"""
    _init_pool()
    for conn in _CONNECTION_POOL.connections.values():
        try:
            conn.close()
        except Exception:
            pass
    _CONNECTION_POOL.connections.clear()

# ---- 请求重试 ----

# 可重试的异常类型
_RETRYABLE_EXCEPTIONS = (
    ConnectionError,
    TimeoutError,
    OSError,
    httplib.HTTPException,
)

def _is_retryable(exc):
    """判断异常是否适合重试（网络层错误）。"""
    if isinstance(exc, RequestException):
        return True
    if isinstance(exc, ResponseException):
        return True
    return isinstance(exc, _RETRYABLE_EXCEPTIONS)


# ---- 核心函数 ----

class MultiPartForm(object):
    """Accumulate the data to be used when posting a form."""

    def __init__(self, charset='utf-8'):
        self.charset = charset
        self.form_fields = []
        self.files = []
        self.boundary = "ALIPAY_SDK_PYTHON_BOUNDARY"
        return

    def get_content_type(self):
        return 'multipart/form-data; boundary=%s' % self.boundary

    def add_field(self, name, value):
        """Add a simple field to the form data."""
        if not isinstance(value, str):
            value = json.dumps(value, ensure_ascii=False)
        self.form_fields.append((name, value))
        return

    def add_file(self, field_name, file_name, file_content, mimetype=None):
        """Add a file to be uploaded."""
        if mimetype is None:
            mimetype = mimetypes.guess_type(file_name)[0] or 'application/octet-stream'
        self.files.append((field_name, file_name, mimetype, file_content))
        return

    def build_body(self):
        """Return a string representing the form data, including attached files."""
        # Build a list of lists, each containing "lines" of the
        # request.  Each part is separated by a boundary string.
        # Once the list is built, return a string where each
        # line is separated by '\r\n'.
        parts = []
        part_boundary = '--' + self.boundary

        # Add the form fields
        parts.extend(
            [bytes(part_boundary.encode(self.charset)),
             bytes(('Content-Disposition: form-data; name="%s"' % name).encode(self.charset)),
             bytes(('Content-Type: text/plain; charset=%s' % self.charset).encode(self.charset)),
             bytes(''.encode(self.charset)),
             bytes(value.encode(self.charset))
            ]
            for name, value in self.form_fields
        )

        # Add the files to upload
        parts.extend(
            [bytes(part_boundary.encode(self.charset)),
             bytes(('Content-Disposition: form-data; name="%s"; filename="%s"' %
                    (field_name, filename)).encode(self.charset)),
             bytes(('Content-Type: %s' % content_type).encode(self.charset)),
             bytes('Content-Transfer-Encoding: binary'.encode(self.charset)),
             bytes(''.encode(self.charset)),
             body,
            ]
            for field_name, filename, content_type, body in self.files
        )

        # Flatten the list and add closing boundary marker,
        # then return CR+LF separated data
        flattened = list(itertools.chain(*parts))
        flattened.append(bytes(('--' + self.boundary + '--').encode(self.charset)))
        flattened.append(bytes(''.encode(self.charset)))
        return bytes('\r\n'.encode(self.charset)).join(flattened)


def url_encode(params, charset):
    query_string = ""
    for (k, v) in params.items():
        value = v
        if not isinstance(value, str):
            value = json.dumps(value, ensure_ascii=False)
        value = quote_plus(value, encoding=charset)
        query_string += ("&" + k + "=" + value)
    query_string = query_string[1:]
    return query_string


def get_http_connection(url, query_string, timeout):
    url_parse_result = urlparse.urlparse(url)
    host = url_parse_result.hostname
    # 默认使用 HTTPS (port 443)，与支付宝网关协议保持一致
    port = 443
    connection = _get_pooled_connection(host, port, timeout)
    if url.find("https") != 0:
        port = 80
        connection = httplib.HTTPConnection(host=host, port=port, timeout=timeout)
    url = url_parse_result.scheme + "://" + url_parse_result.hostname
    if url_parse_result.port:
        url += url_parse_result.port
    url += url_parse_result.path
    url += ('?' + query_string)
    return url, connection


def _do_post_once(url, query_string, headers, params, charset, timeout):
    """执行单次 POST 请求（无重试）。"""
    use_pooled = url.find("https") == 0
    url, connection = get_http_connection(url, query_string, timeout)

    body = None
    if params:
        body = url_encode(params, charset)
    try:
        connection.request("POST", url, body=body, headers=headers)
    except (httplib.HTTPException, OSError, ConnectionError) as e:
        if use_pooled:
            _close_pooled_connections()
        raise RequestException('[' + THREAD_LOCAL.uuid + ']post request failed. ' + str(e))
    response = connection.getresponse()
    if response.status != 200:
        result_body = response.read()
        try:
            response.close()
        except Exception:
            pass
        raise ResponseException('[' + THREAD_LOCAL.uuid + ']invalid http status ' + str(response.status) + \
                               ',detail body:' + str(result_body))
    result = response.read()
    try:
        response.close()
    except Exception:
        pass
    return result


def _do_multipart_post_once(url, query_string, headers, params, multipart_params, charset, timeout):
    """执行单次 multipart POST 请求（无重试）。"""
    use_pooled = url.find("https") == 0
    url, connection = get_http_connection(url, query_string, timeout)

    form = MultiPartForm(charset)
    for key, value in params.items():
        form.add_field(key, value)
    for key, value in multipart_params.items():
        file_item = value
        if file_item and isinstance(file_item, FileItem):
            form.add_file(field_name=key, file_name=file_item.get_file_name(),
                          file_content=file_item.get_file_content(), mimetype=file_item.get_mime_type())
    body = form.build_body()
    if not headers:
        headers = {}
    headers['Content-type'] = form.get_content_type()

    try:
        connection.request("POST", url, body=body, headers=headers)
    except (httplib.HTTPException, OSError, ConnectionError) as e:
        if use_pooled:
            _close_pooled_connections()
        raise RequestException('[' + THREAD_LOCAL.uuid + ']post request failed. ' + str(e))
    response = connection.getresponse()
    if response.status != 200:
        result_body = response.read()
        try:
            response.close()
        except Exception:
            pass
        raise ResponseException('[' + THREAD_LOCAL.uuid + ']invalid http status ' + str(response.status) + \
                                ',detail body:' + str(result_body))
    result = response.read()
    try:
        response.close()
    except Exception:
        pass
    return result


def do_post(url, query_string=None, headers=None, params=None, charset='utf-8',
            timeout=15, max_retries=3):
    """执行 POST 请求，带指数退避重试和连接池复用。"""
    last_exception = None
    for attempt in range(max_retries):
        try:
            return _do_post_once(url, query_string, headers, params, charset, timeout)
        except Exception as e:
            last_exception = e
            if not _is_retryable(e):
                raise
            if attempt < max_retries - 1:
                delay = 0.5 * (2 ** attempt)  # 0.5s, 1s, 2s
                time.sleep(delay)
                continue
            raise
    raise last_exception


def do_multipart_post(url, query_string=None, headers=None, params=None, multipart_params=None,
                      charset='utf-8', timeout=30, max_retries=3):
    """执行 multipart POST 请求，带指数退避重试和连接池复用。"""
    last_exception = None
    for attempt in range(max_retries):
        try:
            return _do_multipart_post_once(url, query_string, headers, params,
                                           multipart_params, charset, timeout)
        except Exception as e:
            last_exception = e
            if not _is_retryable(e):
                raise
            if attempt < max_retries - 1:
                delay = 0.5 * (2 ** attempt)
                time.sleep(delay)
                continue
            raise
    raise last_exception
