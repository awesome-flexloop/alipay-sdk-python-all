#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TakeAwayScopeInfo(AlipayModel):
    circular_area: Optional[str] = None
    code: Optional[str] = None
    min_price: Optional[str] = None
    polygon_area: Optional[str] = None
    shipping_area: Optional[str] = None
    type: Optional[str] = None
