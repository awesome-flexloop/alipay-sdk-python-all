#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.SkuStockInfo import SkuStockInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalItemCalendarstockModifyModel(AlipayModel):
    sku_stock_list: Optional[List[SkuStockInfo]] = None
    store_code: Optional[str] = None
