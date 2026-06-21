#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class StuffStockOutOrderItem(AlipayModel):
    ext_info: Optional[str] = None
    item_name: Optional[str] = None
    item_quantity: Optional[str] = None
    sku_no: Optional[str] = None
