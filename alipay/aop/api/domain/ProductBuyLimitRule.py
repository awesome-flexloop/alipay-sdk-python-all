#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ProductBuyLimitRule(AlipayModel):
    buy_time_limit: Optional[str] = None
    can_buy_limit_type: Optional[str] = None
    can_buy_max_count: Optional[str] = None
    can_buy_min_count: Optional[str] = None
    category_choose_max_count: Optional[str] = None
    category_choose_min_count: Optional[str] = None
    daily_end_time: Optional[str] = None
    daily_start_time: Optional[str] = None
