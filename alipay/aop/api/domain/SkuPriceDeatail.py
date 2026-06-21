#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SkuPriceDeatail(AlipayModel):
    consumables_price: Optional[str] = None
    drug_price: Optional[str] = None
    price: Optional[str] = None
    sku_code: Optional[str] = None
