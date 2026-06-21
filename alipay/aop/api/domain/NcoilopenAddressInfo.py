#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class NcoilopenAddressInfo(AlipayModel):
    city_code: Optional[str] = None
    city_name: Optional[str] = None
    detail_address: Optional[str] = None
    district_code: Optional[str] = None
    district_name: Optional[str] = None
    province_code: Optional[str] = None
    province_name: Optional[str] = None
    receiver_name: Optional[str] = None
    receiver_phone: Optional[str] = None
