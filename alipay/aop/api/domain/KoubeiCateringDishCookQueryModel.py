#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiCateringDishCookQueryModel(AlipayModel):
    cook_id: Optional[str] = None
    cook_status: Optional[str] = None
    detail_catetory_big_id: Optional[str] = None
    detail_catetory_small_id: Optional[str] = None
    detail_status: Optional[str] = None
    dish_id: Optional[str] = None
    merchant_id: Optional[str] = None
