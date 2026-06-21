#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.DiscountInfos import DiscountInfos
from alipay.aop.api.domain.SelectedMealInfo import SelectedMealInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DishList(AlipayModel):
    amount: Optional[str] = None
    batch_no: Optional[str] = None
    discount_amount: Optional[str] = None
    discount_infos: Optional[List[DiscountInfos]] = None
    dish_id: Optional[str] = None
    dish_name: Optional[str] = None
    dish_type: Optional[str] = None
    ext_infos: Optional[str] = None
    num: Optional[str] = None
    out_detail_id: Optional[str] = None
    out_dish_id: Optional[str] = None
    out_dish_infos: Optional[str] = None
    out_sku_id: Optional[str] = None
    price: Optional[str] = None
    selected_meal_info: Optional[List[SelectedMealInfo]] = None
    sku_id: Optional[str] = None
    status: Optional[str] = None
    temporary_dish: Optional[str] = None
    unit: Optional[str] = None
