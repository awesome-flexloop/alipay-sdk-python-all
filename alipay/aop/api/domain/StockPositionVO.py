#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class StockPositionVO(AlipayModel):
    is_show: Optional[str] = None
    position_code: Optional[str] = None
