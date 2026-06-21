#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BizResult(AlipayModel):
    encoded_result_obj: Optional[str] = None
    error_code: Optional[str] = None
    error_msg: Optional[str] = None
    error_view_msg: Optional[str] = None
    need_retry: Optional[str] = None
    success: Optional[str] = None
