#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ItemExtInfo import ItemExtInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ItemSkuCreateInfo(AlipayModel):
    cost_price: Optional[str] = None
    ext_info: Optional[List[ItemExtInfo]] = None
    external_sku_id: Optional[str] = None
    inventory: Optional[str] = None
    original_price: Optional[str] = None
    price: Optional[str] = None
