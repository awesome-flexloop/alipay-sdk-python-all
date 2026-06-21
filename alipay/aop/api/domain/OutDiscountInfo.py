#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OutDiscountInfo(AlipayModel):
    discount_amount: Optional[str] = None
    discount_name: Optional[str] = None
    discount_type: Optional[str] = None
