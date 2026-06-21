#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ItemCalendarStockVO import ItemCalendarStockVO
from alipay.aop.api.domain.SkuCalendarStockListVO import SkuCalendarStockListVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenAppLocalitemCalendarstockSaveModel(AlipayModel):
    calendar_stocks: Optional[List[ItemCalendarStockVO]] = None
    item_id: Optional[str] = None
    out_item_id: Optional[str] = None
    sku_calendar_stocks: Optional[List[SkuCalendarStockListVO]] = None
