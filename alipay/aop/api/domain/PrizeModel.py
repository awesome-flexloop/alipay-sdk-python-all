#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.DiscountByDayModel import DiscountByDayModel
from alipay.aop.api.domain.DiscountModel import DiscountModel
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PrizeModel(AlipayModel):
    active_time: Optional[str] = None
    available_amount: Optional[str] = None
    available_count: Optional[str] = None
    description: Optional[str] = None
    discount_by_day_list: Optional[List[DiscountByDayModel]] = None
    discount_list: Optional[List[DiscountModel]] = None
    expired_time: Optional[str] = None
    ext_info: Optional[str] = None
    name: Optional[str] = None
    prize_id: Optional[str] = None
    status: Optional[str] = None
    total_amount: Optional[str] = None
    type: Optional[str] = None
    used_count: Optional[str] = None
