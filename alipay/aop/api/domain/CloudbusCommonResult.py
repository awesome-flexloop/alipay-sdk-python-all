#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CloudbusCommonResult(AlipayModel):
    code: Optional[str] = None
    data: Optional[str] = None
    message: Optional[str] = None
