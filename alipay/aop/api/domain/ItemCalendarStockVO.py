#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ItemCalendarStockVO(AlipayModel):
    end_date: Optional[str] = None
    exclude_dates: Optional[str] = None
    start_date: Optional[str] = None
    status: Optional[str] = None
    stock_limit: Optional[str] = None
    stock_num: Optional[str] = None
