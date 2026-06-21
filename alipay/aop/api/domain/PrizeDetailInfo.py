#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.CouponInfo import CouponInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PrizeDetailInfo(AlipayModel):
    coupon_info: Optional[List[CouponInfo]] = None
    prize_id: Optional[str] = None
    prize_name: Optional[str] = None
