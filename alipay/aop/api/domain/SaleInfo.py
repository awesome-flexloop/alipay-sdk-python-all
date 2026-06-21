#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SaleInfo(AlipayModel):
    item_num: Optional[str] = None
    month: Optional[str] = None
    sales_amount: Optional[str] = None
    sales_amount_mom: Optional[str] = None
    sales_amount_yoy: Optional[str] = None
    sales_volume: Optional[str] = None
