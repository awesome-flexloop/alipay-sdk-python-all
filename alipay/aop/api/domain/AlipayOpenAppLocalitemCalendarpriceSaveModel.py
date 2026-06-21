#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ItemCalendarPriceVO import ItemCalendarPriceVO
from alipay.aop.api.domain.SkuCalendarPriceListVO import SkuCalendarPriceListVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenAppLocalitemCalendarpriceSaveModel(AlipayModel):
    calendar_prices: Optional[List[ItemCalendarPriceVO]] = None
    item_id: Optional[str] = None
    out_item_id: Optional[str] = None
    sku_calendar_prices: Optional[List[SkuCalendarPriceListVO]] = None
