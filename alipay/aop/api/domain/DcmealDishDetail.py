#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DcmealDishDetail(AlipayModel):
    desc: Optional[str] = None
    dish_id: Optional[str] = None
    dish_name: Optional[str] = None
    dish_price: Optional[str] = None
    dish_sale_amount: Optional[str] = None
    nutrition: Optional[str] = None
    unit: Optional[str] = None
    weight: Optional[str] = None
    weight_type: Optional[str] = None
