#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class HonorCouponSendResultDTO(AlipayModel):
    channel_customer_id: Optional[str] = None
    coupon_name: Optional[str] = None
    coupon_no: Optional[str] = None
    coupon_type: Optional[str] = None
    end_time: Optional[str] = None
    start_time: Optional[str] = None
