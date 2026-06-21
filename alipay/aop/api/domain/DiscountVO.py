#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DiscountVO(AlipayModel):
    activity_code: Optional[str] = None
    activity_id: Optional[str] = None
    amount_discount: Optional[str] = None
    platform_cost: Optional[str] = None
    seller_cost: Optional[str] = None
