#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class HonorCouponDTO(AlipayModel):
    coupon_name: Optional[str] = None
    coupon_no: Optional[str] = None
    coupon_type: Optional[str] = None
    end_time: Optional[str] = None
    receive_time: Optional[str] = None
    select_status: Optional[str] = None
    start_time: Optional[str] = None
    status: Optional[str] = None
    unusable_reason: Optional[str] = None
    use_rules: Optional[str] = None
    used_time: Optional[str] = None
