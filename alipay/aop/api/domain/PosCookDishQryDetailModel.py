#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PosCookDishQryDetailModel(AlipayModel):
    category_big_id: Optional[str] = None
    dish_id: Optional[str] = None
    dish_img: Optional[str] = None
    dish_name: Optional[str] = None
    dish_stall_ref: Optional[str] = None
    min_price: Optional[str] = None
    multi_spec: Optional[str] = None
    special_tag: Optional[str] = None
    spicy_tag: Optional[str] = None
    status: Optional[str] = None
    type: Optional[str] = None
    unit_name: Optional[str] = None
