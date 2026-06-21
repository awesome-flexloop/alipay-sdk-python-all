#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RecyclePriceInfo(AlipayModel):
    assess_amount: Optional[str] = None
    max_price: Optional[str] = None
    min_price: Optional[str] = None
    price_code: Optional[str] = None
