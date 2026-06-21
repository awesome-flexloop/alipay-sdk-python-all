#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ShiftStockVO import ShiftStockVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SkuStockInfo(AlipayModel):
    shift_stock_list: Optional[List[ShiftStockVO]] = None
    sku_code: Optional[str] = None
