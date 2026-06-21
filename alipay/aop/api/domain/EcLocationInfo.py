#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EcLocationInfo(AlipayModel):
    address: Optional[str] = None
    city_id: Optional[str] = None
    city_name: Optional[str] = None
    district_id: Optional[str] = None
    district_name: Optional[str] = None
    latitude: Optional[str] = None
    longitude: Optional[str] = None
    poi_id: Optional[str] = None
    province_id: Optional[str] = None
    province_name: Optional[str] = None
