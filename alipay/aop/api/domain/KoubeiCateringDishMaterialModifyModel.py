#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.KbdishMaterialInfo import KbdishMaterialInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiCateringDishMaterialModifyModel(AlipayModel):
    kb_dish_material_info: Optional[KbdishMaterialInfo] = None
