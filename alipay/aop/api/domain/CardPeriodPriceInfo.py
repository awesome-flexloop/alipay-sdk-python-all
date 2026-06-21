#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CardPeriodPriceInfo(AlipayModel):
    original_price: Optional[str] = None
    period: Optional[str] = None
    sale_price: Optional[str] = None
