#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiCateringDishQueryModel(AlipayModel):
    catetory_big_id: Optional[str] = None
    catetory_small_id: Optional[str] = None
    dish_cuisine: Optional[str] = None
    dish_id: Optional[str] = None
    dish_name: Optional[str] = None
    dish_status: Optional[str] = None
    en_remember_code: Optional[str] = None
    merchant_id: Optional[str] = None
    nb_remember_code: Optional[str] = None
    shop_id: Optional[str] = None
    sku_id: Optional[str] = None
