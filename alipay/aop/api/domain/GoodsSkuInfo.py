#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class GoodsSkuInfo(AlipayModel):
    price_money: Optional[str] = None
    price_text: Optional[str] = None
    prop_path: Optional[str] = None
    quantity: Optional[str] = None
    sku_desc: Optional[str] = None
    sku_id: Optional[str] = None
