#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DMVLocation(AlipayModel):
    city: Optional[str] = None
    city_code: Optional[str] = None
    district: Optional[str] = None
    district_code: Optional[str] = None
    province: Optional[str] = None
    province_code: Optional[str] = None
