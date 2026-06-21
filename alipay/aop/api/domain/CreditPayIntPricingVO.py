#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.CreditPayDayRangePricingVO import CreditPayDayRangePricingVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CreditPayIntPricingVO(AlipayModel):
    actual_day_int_rate: Optional[str] = None
    actual_int: Optional[str] = None
    actual_int_rate: Optional[str] = None
    day_range_pricing_list: Optional[List[CreditPayDayRangePricingVO]] = None
    origin_day_int_rate: Optional[str] = None
    origin_int: Optional[str] = None
    origin_int_rate: Optional[str] = None
