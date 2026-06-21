#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ShopMaterialsValidInfo import ShopMaterialsValidInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenSpNordermaterialsMaterialsEvaluateModel(AlipayModel):
    production_order_no: Optional[str] = None
    shop_materials_valid_info: Optional[List[ShopMaterialsValidInfo]] = None
