#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.CmItemSkuInfo import CmItemSkuInfo
from alipay.aop.api.domain.ItemExtInfo import ItemExtInfo
from alipay.aop.api.domain.ItemPropertyInfo import ItemPropertyInfo
from alipay.aop.api.domain.MaterialInfo import MaterialInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CmItemInfo(AlipayModel):
    description: Optional[str] = None
    ext_info: Optional[List[ItemExtInfo]] = None
    front_category_id_list: Optional[str] = None
    gmt_create: Optional[str] = None
    gmt_modified: Optional[str] = None
    item_id: Optional[str] = None
    material_list: Optional[List[MaterialInfo]] = None
    name: Optional[str] = None
    property_list: Optional[List[ItemPropertyInfo]] = None
    sku_list: Optional[List[CmItemSkuInfo]] = None
    standard_category_id: Optional[str] = None
    status: Optional[str] = None
    target_id: Optional[str] = None
    target_type: Optional[str] = None
    type: Optional[str] = None
