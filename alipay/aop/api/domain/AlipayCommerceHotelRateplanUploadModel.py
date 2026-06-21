#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.BookingRule import BookingRule
from alipay.aop.api.domain.HotelPromotionStaticInfo import HotelPromotionStaticInfo
from alipay.aop.api.domain.RatePlan import RatePlan
from alipay.aop.api.domain.RefundRule import RefundRule
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceHotelRateplanUploadModel(AlipayModel):
    booking_rules: Optional[List[BookingRule]] = None
    hotel_id: Optional[str] = None
    increment: Optional[str] = None
    promotion_static_info_list: Optional[List[HotelPromotionStaticInfo]] = None
    rate_plans: Optional[List[RatePlan]] = None
    refund_rules: Optional[List[RefundRule]] = None
