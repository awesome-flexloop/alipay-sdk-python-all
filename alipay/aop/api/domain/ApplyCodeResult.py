#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.CodeResult import CodeResult
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ApplyCodeResult(AlipayModel):
    biz_id: Optional[str] = None
    code_result: Optional[CodeResult] = None
    error_code: Optional[str] = None
    error_message: Optional[str] = None
    success: Optional[str] = None
