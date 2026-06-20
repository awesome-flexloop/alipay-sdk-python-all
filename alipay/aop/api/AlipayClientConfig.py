#!/usr/bin/env python3
# -*- coding: utf-8 -*-
'''
Created on 2017-12-20

@author: liuqun
'''
from __future__ import annotations
from typing import Any


class AlipayClientConfig(object):

    def __init__(self, sandbox_debug: bool = False) -> None:

        # 开发者应用id
        self._app_id: str = ''
        # 请求签名类型，推荐RSA2
        self._sign_type: str = 'RSA2'
        # 开发者应用私钥
        self._app_private_key: str = ''
        # 蚂蚁金服开放平台公钥
        self._alipay_public_key: str = ''

        # 蚂蚁金服开放平台网关地址
        self._server_url: str = "https://openapi.alipay.com/gateway.do"
        if sandbox_debug:
            self._server_url = "https://openapi.alipaydev.com/gateway.do"
        # 请求字符集，默认utf-8
        self._charset: str = 'utf-8'
        # 请求响应报文格式
        self._format: str = 'json'

        ## 以下为可选参数
        # 请求加密类型（对称加密算法）
        self._encrypt_type: str = ''
        # 请求加密密钥
        self._encrypt_key: str = ''
        # 请求读取超时，单位秒，默认15s
        self._timeout: int = 15
        # 请求最大重试次数，默认3次
        self._max_retries: int = 3

        # 是否跳过签名
        self._skip_sign: bool = False

    @property
    def app_id(self) -> str:
        return self._app_id

    @app_id.setter
    def app_id(self, value: str) -> None:
        self._app_id = value

    @property
    def sign_type(self) -> str:
        return self._sign_type

    @sign_type.setter
    def sign_type(self, value: str) -> None:
        self._sign_type = value

    @property
    def app_private_key(self) -> str:
        return self._app_private_key

    @app_private_key.setter
    def app_private_key(self, value: str) -> None:
        self._app_private_key = value

    @property
    def alipay_public_key(self) -> str:
        return self._alipay_public_key

    @alipay_public_key.setter
    def alipay_public_key(self, value: str) -> None:
        self._alipay_public_key = value

    @property
    def server_url(self) -> str:
        return self._server_url

    @server_url.setter
    def server_url(self, value: str) -> None:
        self._server_url = value

    @property
    def charset(self) -> str:
        return self._charset

    @charset.setter
    def charset(self, value: str) -> None:
        self._charset = value

    @property
    def format(self) -> str:
        return self._format

    @format.setter
    def format(self, value: str) -> None:
        self._format = value

    @property
    def encrypt_type(self) -> str:
        return self._encrypt_type

    @encrypt_type.setter
    def encrypt_type(self, value: str) -> None:
        self._encrypt_type = value

    @property
    def encrypt_key(self) -> str:
        return self._encrypt_key

    @encrypt_key.setter
    def encrypt_key(self, value: str) -> None:
        self._encrypt_key = value

    @property
    def timeout(self) -> int:
        return self._timeout

    @timeout.setter
    def timeout(self, value: int) -> None:
        self._timeout = value

    @property
    def max_retries(self) -> int:
        return self._max_retries

    @max_retries.setter
    def max_retries(self, value: int) -> None:
        self._max_retries = value

    @property
    def skip_sign(self) -> bool:
        return self._skip_sign

    @skip_sign.setter
    def skip_sign(self, value: bool) -> None:
        self._skip_sign = value
