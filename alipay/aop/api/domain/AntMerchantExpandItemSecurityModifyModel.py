#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ItemPropertyInfo import ItemPropertyInfo
from alipay.aop.api.domain.MaterialModifyInfo import MaterialModifyInfo
from alipay.aop.api.domain.SkuModifyInfo import SkuModifyInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntMerchantExpandItemSecurityModifyModel(AlipayModel):
    description: Optional[str] = None
    front_category_id_list: Optional[str] = None
    item_id: Optional[str] = None
    material_list: Optional[List[MaterialModifyInfo]] = None
    name: Optional[str] = None
    property_list: Optional[List[ItemPropertyInfo]] = None
    sku_list: Optional[List[SkuModifyInfo]] = None
    status: Optional[str] = None
    type: Optional[str] = None
