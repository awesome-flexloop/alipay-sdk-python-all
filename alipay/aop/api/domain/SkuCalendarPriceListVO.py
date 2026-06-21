#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ItemCalendarPriceVO import ItemCalendarPriceVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SkuCalendarPriceListVO(AlipayModel):
    calendar_prices: Optional[List[ItemCalendarPriceVO]] = None
    out_sku_id: Optional[str] = None
