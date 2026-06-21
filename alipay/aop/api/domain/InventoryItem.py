#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InventoryItem(AlipayModel):
    available_qty: Optional[str] = None
    ext_info: Optional[str] = None
    on_hand_qty: Optional[str] = None
    sku_no: Optional[str] = None
    total_qty: Optional[str] = None
    warehouse_code: Optional[str] = None
