#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AppItemSPUPriceVO(AlipayModel):
    has_price: Optional[str] = None
    original_price: Optional[str] = None
    original_price_max: Optional[str] = None
    original_price_min: Optional[str] = None
    price: Optional[str] = None
    price_max: Optional[str] = None
    price_min: Optional[str] = None
    price_unit: Optional[str] = None
