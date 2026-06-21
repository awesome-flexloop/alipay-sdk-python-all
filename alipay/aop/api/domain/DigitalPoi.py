#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DigitalPoi(AlipayModel):
    address: Optional[str] = None
    category_one: Optional[str] = None
    category_two: Optional[str] = None
    city_code: Optional[str] = None
    district_code: Optional[str] = None
    latitude: Optional[str] = None
    longitude: Optional[str] = None
    name: Optional[str] = None
    poi_mid: Optional[str] = None
    province_code: Optional[str] = None
