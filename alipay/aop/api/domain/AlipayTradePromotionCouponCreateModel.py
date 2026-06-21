#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.PromotionCoupon import PromotionCoupon
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayTradePromotionCouponCreateModel(AlipayModel):
    request_info: Optional[PromotionCoupon] = None
