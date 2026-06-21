#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DishRecommend(AlipayModel):
    buy_posibility: Optional[str] = None
    dish_id: Optional[str] = None
    dish_name: Optional[str] = None
    dish_num: Optional[str] = None
    dish_skuid: Optional[str] = None
    info_code: Optional[str] = None
