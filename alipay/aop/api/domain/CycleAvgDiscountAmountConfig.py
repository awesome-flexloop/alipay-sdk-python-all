#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CycleAvgDiscountAmountConfig(AlipayModel):
    avg_discount_amount: Optional[str] = None
    day_of_week: Optional[str] = None
    order: Optional[str] = None
