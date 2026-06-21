#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PromotionCoupon(AlipayModel):
    amount_off: Optional[str] = None
    coupon_id: Optional[str] = None
    duration: Optional[str] = None
    duration_in_iterations: Optional[str] = None
    name: Optional[str] = None
    percent_off: Optional[str] = None
    redeem_by: Optional[str] = None
