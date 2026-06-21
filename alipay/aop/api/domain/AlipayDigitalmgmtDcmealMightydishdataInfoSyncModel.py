#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDigitalmgmtDcmealMightydishdataInfoSyncModel(AlipayModel):
    allergy_risk: Optional[str] = None
    campus_id: Optional[str] = None
    campus_name: Optional[str] = None
    category_id: Optional[str] = None
    create_date: Optional[str] = None
    dietary: Optional[str] = None
    dish_img: Optional[str] = None
    food_id: Optional[str] = None
    food_name: Optional[str] = None
    food_no: Optional[str] = None
    labs_healthcard: Optional[str] = None
    nutrition: Optional[str] = None
    price: Optional[str] = None
    restaurant_id: Optional[str] = None
    restaurant_name: Optional[str] = None
    special_population: Optional[str] = None
    state: Optional[str] = None
    unit: Optional[str] = None
    update_date: Optional[str] = None
    weight: Optional[str] = None
    weight_type: Optional[str] = None
