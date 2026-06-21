#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RentCarLocation(AlipayModel):
    city_code: Optional[str] = None
    city_name: Optional[str] = None
    county_code: Optional[str] = None
    county_name: Optional[str] = None
    detail_address: Optional[str] = None
    latitude: Optional[str] = None
    longitude: Optional[str] = None
    poi_name: Optional[str] = None
