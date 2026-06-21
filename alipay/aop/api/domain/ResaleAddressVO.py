#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ResaleAddressVO(AlipayModel):
    address: Optional[str] = None
    city_code: Optional[str] = None
    district_code: Optional[str] = None
    mobile: Optional[str] = None
    name: Optional[str] = None
    province_code: Optional[str] = None
