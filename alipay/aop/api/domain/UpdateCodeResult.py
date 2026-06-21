#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class UpdateCodeResult(AlipayModel):
    biz_id: Optional[str] = None
    code_token: Optional[str] = None
    context_data: Optional[str] = None
    error_code: Optional[str] = None
    error_message: Optional[str] = None
    success: Optional[str] = None
