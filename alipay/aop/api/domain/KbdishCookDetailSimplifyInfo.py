#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KbdishCookDetailSimplifyInfo(AlipayModel):
    out_dish_id: Optional[str] = None
    out_sku_id: Optional[str] = None
    sell_price: Optional[str] = None
    sort: Optional[str] = None
    time_ranges: Optional[str] = None
