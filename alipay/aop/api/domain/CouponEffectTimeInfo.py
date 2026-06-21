#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CouponEffectTimeInfo(AlipayModel):
    coupon_absolutely_begin_time: Optional[str] = None
    coupon_absolutely_end_time: Optional[str] = None
    coupon_available_period_type: Optional[str] = None
    coupon_relative_begin_rounding_type: Optional[str] = None
    coupon_relative_begin_value: Optional[str] = None
    coupon_relative_end_rounding_type: Optional[str] = None
    coupon_relative_end_value: Optional[str] = None
