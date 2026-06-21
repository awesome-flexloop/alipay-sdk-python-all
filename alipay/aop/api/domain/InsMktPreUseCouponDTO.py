#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InsMktPreUseCouponDTO(AlipayModel):
    asset_id: Optional[str] = None
    coupon_id: Optional[str] = None
    coupon_type: Optional[str] = None
    coupon_value: Optional[str] = None
    pre_use: Optional[str] = None
    reason: Optional[str] = None
