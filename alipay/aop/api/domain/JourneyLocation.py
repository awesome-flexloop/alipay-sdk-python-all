#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.OrderExtInfo import OrderExtInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class JourneyLocation(AlipayModel):
    aoi_id: Optional[str] = None
    city: Optional[str] = None
    ext_info: Optional[List[OrderExtInfo]] = None
    location_id: Optional[str] = None
    location_id_type: Optional[str] = None
    merchant_division_id: Optional[str] = None
    merchant_id: Optional[str] = None
    merchant_poi: Optional[str] = None
    name: Optional[str] = None
    poi_id: Optional[str] = None
