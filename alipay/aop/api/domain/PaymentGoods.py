#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PaymentGoods(AlipayModel):
    brand: Optional[str] = None
    category: Optional[str] = None
    quantity: Optional[str] = None
    remark: Optional[str] = None
    title: Optional[str] = None
    unit_amount: Optional[str] = None
    unit_currency: Optional[str] = None
