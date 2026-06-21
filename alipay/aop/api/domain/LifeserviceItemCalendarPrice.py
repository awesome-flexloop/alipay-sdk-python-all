#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.LifeserviceItemDatePrice import LifeserviceItemDatePrice
from alipay.aop.api.domain.LifeserviceItemWeekPrice import LifeserviceItemWeekPrice
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class LifeserviceItemCalendarPrice(AlipayModel):
    date_price_list: Optional[List[LifeserviceItemDatePrice]] = None
    original_price: Optional[str] = None
    sale_price: Optional[str] = None
    week_price_list: Optional[List[LifeserviceItemWeekPrice]] = None
