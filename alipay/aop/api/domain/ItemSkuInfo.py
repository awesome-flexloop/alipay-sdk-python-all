#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ItemExtInfo import ItemExtInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ItemSkuInfo(AlipayModel):
    cost_price: Optional[str] = None
    ext_info: Optional[List[ItemExtInfo]] = None
    gmt_create: Optional[str] = None
    gmt_modified: Optional[str] = None
    item_id: Optional[str] = None
    original_price: Optional[str] = None
    price: Optional[str] = None
    sku_id: Optional[str] = None
    status: Optional[str] = None
