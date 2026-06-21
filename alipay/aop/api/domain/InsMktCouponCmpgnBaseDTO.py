#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InsMktCouponCmpgnBaseDTO(AlipayModel):
    campaign_id: Optional[str] = None
    coupon_type: Optional[str] = None
    coupon_upper_value: Optional[str] = None
    coupon_value: Optional[str] = None
