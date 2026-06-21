#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MdAddressInfo(AlipayModel):
    city_name: Optional[str] = None
    country_name: Optional[str] = None
    detail_address: Optional[str] = None
    district_name: Optional[str] = None
    latitude: Optional[str] = None
    longitude: Optional[str] = None
    province_name: Optional[str] = None
