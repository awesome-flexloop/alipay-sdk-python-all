#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.SelectedMealSideInfo import SelectedMealSideInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SelectedMealInfo(AlipayModel):
    add_price: Optional[str] = None
    dish_id: Optional[str] = None
    dish_name: Optional[str] = None
    ext_infos: Optional[str] = None
    meal_side_list: Optional[List[SelectedMealSideInfo]] = None
    num: Optional[str] = None
    out_dish_id: Optional[str] = None
    out_dish_infos: Optional[str] = None
    out_sku_id: Optional[str] = None
    side_price: Optional[str] = None
    sku_id: Optional[str] = None
    type: Optional[str] = None
    unit: Optional[str] = None
