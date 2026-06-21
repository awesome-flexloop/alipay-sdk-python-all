#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ItemSkuPropertyInfo import ItemSkuPropertyInfo
from alipay.aop.api.domain.MaterialCreateInfo import MaterialCreateInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SkuCreateInfo(AlipayModel):
    inventory: Optional[str] = None
    material_list: Optional[List[MaterialCreateInfo]] = None
    original_price: Optional[str] = None
    price: Optional[str] = None
    property_list: Optional[List[ItemSkuPropertyInfo]] = None
