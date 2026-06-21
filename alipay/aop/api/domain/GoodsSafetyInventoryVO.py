#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class GoodsSafetyInventoryVO(AlipayModel):
    gmt_create: Optional[str] = None
    gmt_modified: Optional[str] = None
    goods_code: Optional[str] = None
    historical_daily_sales: Optional[str] = None
    min_order_num: Optional[str] = None
    purchase_cycle: Optional[str] = None
    safety_inventory: Optional[str] = None
    target_inventory: Optional[str] = None
    warehouse_code: Optional[str] = None
