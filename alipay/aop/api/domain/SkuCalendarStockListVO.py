#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ItemCalendarStockVO import ItemCalendarStockVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SkuCalendarStockListVO(AlipayModel):
    calendar_stocks: Optional[List[ItemCalendarStockVO]] = None
    out_sku_id: Optional[str] = None
