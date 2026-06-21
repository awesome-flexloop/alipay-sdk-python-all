#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.Dishes import Dishes
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiCateringDishRecommendQueryModel(AlipayModel):
    dish_id: Optional[str] = None
    dish_list: Optional[List[Dishes]] = None
    merchent_pid: Optional[str] = None
    people: Optional[str] = None
    per_price: Optional[str] = None
    shop_id: Optional[str] = None
    type: Optional[str] = None
    user_id: Optional[str] = None
