#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ItemExtInfo import ItemExtInfo
from alipay.aop.api.domain.ItemPropertyInfo import ItemPropertyInfo
from alipay.aop.api.domain.MaterialCreateInfo import MaterialCreateInfo
from alipay.aop.api.domain.SkuCreateInfo import SkuCreateInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntMerchantExpandItemOpenCreateModel(AlipayModel):
    description: Optional[str] = None
    ext_info: Optional[List[ItemExtInfo]] = None
    material_list: Optional[List[MaterialCreateInfo]] = None
    name: Optional[str] = None
    property_list: Optional[List[ItemPropertyInfo]] = None
    scene: Optional[str] = None
    sku_list: Optional[List[SkuCreateInfo]] = None
    standard_category_id: Optional[str] = None
    target_id: Optional[str] = None
    target_type: Optional[str] = None
    type: Optional[str] = None
