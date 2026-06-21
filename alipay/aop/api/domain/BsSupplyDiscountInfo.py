#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BsSupplyDiscountInfo(AlipayModel):
    amount: Optional[str] = None
    ceiling_amount: Optional[str] = None
    floor_amount: Optional[str] = None
    origin_amount: Optional[str] = None
    special_amount: Optional[str] = None
    voucher_discount_percent: Optional[str] = None
