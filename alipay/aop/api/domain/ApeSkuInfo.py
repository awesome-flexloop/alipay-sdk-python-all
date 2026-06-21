#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ApeSkuInfo(AlipayModel):
    origin_price: Optional[str] = None
    sale_price: Optional[str] = None
    sku_id: Optional[str] = None
    specification: Optional[str] = None
    status: Optional[str] = None
    stock_num: Optional[str] = None
