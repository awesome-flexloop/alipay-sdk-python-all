#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DcmealDishArrangeDetail(AlipayModel):
    arrange_id: Optional[str] = None
    campus_id: Optional[str] = None
    campus_name: Optional[str] = None
    food_id: Optional[str] = None
    food_name: Optional[str] = None
    meal_type: Optional[str] = None
    price: Optional[str] = None
    restaurant_id: Optional[str] = None
    restaurant_name: Optional[str] = None
    terminal_id: Optional[str] = None
    terminal_name: Optional[str] = None
