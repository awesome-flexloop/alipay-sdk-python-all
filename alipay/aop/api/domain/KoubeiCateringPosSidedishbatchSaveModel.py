#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.PosDishMaterialModel import PosDishMaterialModel
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiCateringPosSidedishbatchSaveModel(AlipayModel):
    dish_ids: Optional[str] = None
    dish_material_list: Optional[List[PosDishMaterialModel]] = None
    merchant_id: Optional[str] = None
    shop_id: Optional[str] = None
