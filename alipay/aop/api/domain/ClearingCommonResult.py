#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ClearingCommonResult(AlipayModel):
    result_code: Optional[str] = None
    result_description: Optional[str] = None
    success: Optional[str] = None
