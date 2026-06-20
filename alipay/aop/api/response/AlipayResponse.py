#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from __future__ import annotations
from typing import Any, Optional, Dict
import json


class AlipayResponse(object):

    # 支付宝网关标准成功码
    SUCCESS_CODE: str = "10000"

    def __init__(self) -> None:
        self.code: Optional[str] = None
        self.msg: Optional[str] = None
        self.sub_code: Optional[str] = None
        self.sub_msg: Optional[str] = None
        self.body: Optional[str] = None
        self.http_status_code: Optional[int] = None

    def is_success(self) -> bool:
        """判断响应是否成功。

        同时校验 code（主响应码，应为 10000）和 sub_code（子错误码，应为空）。
        支付宝网关在业务成功时返回 code=10000，业务失败时 code=40004 或其他非 10000 值，
        此时 sub_code 可能仍为空，故必须同时检查 code。
        """
        return self.code == self.SUCCESS_CODE and not self.sub_code

    def parse_response_content(self, response_content: str) -> Dict[str, Any]:
        response = json.loads(response_content)
        if 'code' in response:
            self.code = response['code']
        if 'msg' in response:
            self.msg = response['msg']
        if 'sub_code' in response:
            self.sub_code = response['sub_code']
        if 'sub_msg' in response:
            self.sub_msg = response['sub_msg']
        self.body = response_content
        return response
