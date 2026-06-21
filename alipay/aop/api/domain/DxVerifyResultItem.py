#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DxVerifyResultItem(AlipayModel):
    error_code: Optional[str] = None
    error_msg: Optional[str] = None
    input: Optional[str] = None
    line: Optional[str] = None
    output: Optional[str] = None
    predict: Optional[str] = None
    success: Optional[str] = None
    trace: Optional[str] = None
