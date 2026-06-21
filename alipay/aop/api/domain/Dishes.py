#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class Dishes(AlipayModel):
    dish_id: Optional[str] = None
    dish_name: Optional[str] = None
    dish_num: Optional[str] = None
    dish_price: Optional[str] = None
    dish_real_price: Optional[str] = None
    dish_skuid: Optional[str] = None
