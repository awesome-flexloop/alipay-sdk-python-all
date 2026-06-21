#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AddressBean(AlipayModel):
    city: Optional[str] = None
    city_code: Optional[str] = None
    detail_address: Optional[str] = None
    district: Optional[str] = None
    district_code: Optional[str] = None
    latitude: Optional[str] = None
    longitude: Optional[str] = None
    province: Optional[str] = None
    province_code: Optional[str] = None
