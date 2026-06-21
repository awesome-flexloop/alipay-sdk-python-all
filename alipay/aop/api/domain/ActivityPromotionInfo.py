#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.ActivityPromotionDuration import ActivityPromotionDuration
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ActivityPromotionInfo(AlipayModel):
    activity_promotion_duration: Optional[ActivityPromotionDuration] = None
    ceil_promotion_amount: Optional[str] = None
    deduction_amount: Optional[str] = None
    discount_ratio: Optional[str] = None
    product_type: Optional[str] = None
    promotion_type: Optional[str] = None
    threshold_amount: Optional[str] = None
