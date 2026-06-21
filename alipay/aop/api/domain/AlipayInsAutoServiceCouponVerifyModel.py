#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayInsAutoServiceCouponVerifyModel(AlipayModel):
    biz_data: Optional[str] = None
    coupon_id: Optional[str] = None
    event: Optional[str] = None
    event_date: Optional[str] = None
    out_biz_no: Optional[str] = None
    sp_coupon_id: Optional[str] = None
    user_id: Optional[str] = None
