#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SnsTradeDataResult(AlipayModel):
    ch_info: Optional[str] = None
    trd_count: Optional[str] = None
