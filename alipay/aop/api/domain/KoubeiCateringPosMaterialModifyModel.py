#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiCateringPosMaterialModifyModel(AlipayModel):
    material_id: Optional[str] = None
    material_name: Optional[str] = None
    sell_price: Optional[str] = None
    shop_id: Optional[str] = None
