#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AppItemSkuCalendarStock import AppItemSkuCalendarStock
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenAppItemCalendarstockSaveModel(AlipayModel):
    item_id: Optional[str] = None
    out_item_id: Optional[str] = None
    sku_calendar_stocks: Optional[List[AppItemSkuCalendarStock]] = None
