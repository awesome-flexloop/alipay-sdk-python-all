#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CarModel(AlipayModel):
    brand_name: Optional[str] = None
    config_name: Optional[str] = None
    engine_desc: Optional[str] = None
    family_short_name: Optional[str] = None
    gear_box_type: Optional[str] = None
    purchase_price: Optional[str] = None
    seat: Optional[str] = None
    seat_max: Optional[str] = None
    seat_min: Optional[str] = None
    vehicle_class_code: Optional[str] = None
    vehicle_code: Optional[str] = None
    vehicle_name: Optional[str] = None
    year_pattern: Optional[str] = None
