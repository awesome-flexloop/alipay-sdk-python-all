#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.HotelPromotionDetail import HotelPromotionDetail
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class NightlyRate(AlipayModel):
    add_bed: Optional[str] = None
    basis: Optional[str] = None
    breakfast: Optional[str] = None
    cost: Optional[str] = None
    date: Optional[str] = None
    inventory: Optional[str] = None
    member: Optional[str] = None
    price_discount_value: Optional[str] = None
    promotion_list: Optional[List[HotelPromotionDetail]] = None
    promotion_tag: Optional[str] = None
    promotion_type: Optional[str] = None
    status: Optional[str] = None
