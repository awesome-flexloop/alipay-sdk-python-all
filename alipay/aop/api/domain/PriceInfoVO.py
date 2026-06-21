#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PriceInfoVO(AlipayModel):
    additional_price: Optional[str] = None
    discounted_price: Optional[str] = None
    freight: Optional[str] = None
    order_price: Optional[str] = None
    receipt_amount: Optional[str] = None
