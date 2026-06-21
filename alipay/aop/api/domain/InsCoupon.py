#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InsCoupon(AlipayModel):
    actual_coupon_value: Optional[str] = None
    actual_discount_cash: Optional[str] = None
    coupon_id: Optional[str] = None
    coupon_type: Optional[str] = None
    coupon_value: Optional[str] = None
