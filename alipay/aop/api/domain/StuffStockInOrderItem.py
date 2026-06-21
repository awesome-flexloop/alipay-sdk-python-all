#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class StuffStockInOrderItem(AlipayModel):
    ext_info: Optional[str] = None
    qty: Optional[str] = None
    sku_no: Optional[str] = None
