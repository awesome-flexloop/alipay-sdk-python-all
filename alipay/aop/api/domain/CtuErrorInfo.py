#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CtuErrorInfo(AlipayModel):
    check_result: Optional[str] = None
    error_code: Optional[str] = None
    error_msg: Optional[str] = None
    risk_temp_code: Optional[str] = None
