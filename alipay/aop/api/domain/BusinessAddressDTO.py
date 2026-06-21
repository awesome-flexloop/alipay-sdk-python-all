#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BusinessAddressDTO(AlipayModel):
    city_code: Optional[str] = None
    country_code: Optional[str] = None
    detail_address: Optional[str] = None
    district_code: Optional[str] = None
    province_code: Optional[str] = None
    town_code: Optional[str] = None
