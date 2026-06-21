#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SelectedMealSideInfo(AlipayModel):
    add_price: Optional[str] = None
    dish_id: Optional[str] = None
    dish_name: Optional[str] = None
    ext_infos: Optional[str] = None
    num: Optional[str] = None
    out_dish_id: Optional[str] = None
    out_dish_infos: Optional[str] = None
    out_sku_id: Optional[str] = None
    side_price: Optional[str] = None
    sku_id: Optional[str] = None
    type: Optional[str] = None
    unit: Optional[str] = None
