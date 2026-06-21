#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ItemExtInfo import ItemExtInfo
from alipay.aop.api.domain.ItemPropertyInfo import ItemPropertyInfo
from alipay.aop.api.domain.MaterialModifyInfo import MaterialModifyInfo
from alipay.aop.api.domain.SkuModifyInfo import SkuModifyInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntMerchantExpandItemOpenModifyModel(AlipayModel):
    description: Optional[str] = None
    ext_info: Optional[List[ItemExtInfo]] = None
    item_id: Optional[str] = None
    material_list: Optional[List[MaterialModifyInfo]] = None
    name: Optional[str] = None
    property_list: Optional[List[ItemPropertyInfo]] = None
    sku_list: Optional[List[SkuModifyInfo]] = None
    standard_category_id: Optional[str] = None
    status: Optional[str] = None
    type: Optional[str] = None
