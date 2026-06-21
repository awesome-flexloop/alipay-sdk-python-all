#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AppItemCalendarStock import AppItemCalendarStock
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AppItemSkuCalendarStock(AlipayModel):
    calendar_stocks: Optional[List[AppItemCalendarStock]] = None
    out_sku_id: Optional[str] = None
