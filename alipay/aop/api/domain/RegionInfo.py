#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RegionInfo(AlipayModel):
    area_code: Optional[str] = None
    area_name: Optional[str] = None
    city_code: Optional[str] = None
    city_name: Optional[str] = None
    province_code: Optional[str] = None
    province_name: Optional[str] = None
