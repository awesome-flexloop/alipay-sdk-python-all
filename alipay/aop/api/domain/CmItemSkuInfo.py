#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ItemSkuPropertyInfo import ItemSkuPropertyInfo
from alipay.aop.api.domain.MaterialInfo import MaterialInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CmItemSkuInfo(AlipayModel):
    gmt_create: Optional[str] = None
    gmt_modified: Optional[str] = None
    inventory: Optional[str] = None
    item_id: Optional[str] = None
    material_list: Optional[List[MaterialInfo]] = None
    original_price: Optional[str] = None
    price: Optional[str] = None
    remain_inventory: Optional[str] = None
    sku_id: Optional[str] = None
    sku_property_list: Optional[List[ItemSkuPropertyInfo]] = None
    status: Optional[str] = None
