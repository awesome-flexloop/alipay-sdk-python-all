#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SkuInfo(AlipayModel):
    price_cent: Optional[str] = None
    reserve_price: Optional[str] = None
    sku_id: Optional[str] = None
