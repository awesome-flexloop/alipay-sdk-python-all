#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDataServiceResult(AlipayModel):
    code: Optional[str] = None
    message: Optional[str] = None
    result: Optional[str] = None
    success: Optional[str] = None
