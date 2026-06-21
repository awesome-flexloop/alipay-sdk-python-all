#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BusinessRelationShopAddresss(AlipayModel):
    address: Optional[str] = None
    city_code: Optional[str] = None
    district_code: Optional[str] = None
    latitude: Optional[str] = None
    longitude: Optional[str] = None
    poiid: Optional[str] = None
    province_code: Optional[str] = None
    type: Optional[str] = None
