#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DiscountInfoConfigInfo(AlipayModel):
    discount_threshold_amt: Optional[str] = None
    discount_type: Optional[str] = None
    discount_value: Optional[str] = None
