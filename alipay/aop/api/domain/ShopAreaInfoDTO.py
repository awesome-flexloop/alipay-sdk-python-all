#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ShopAreaInfoDTO(AlipayModel):
    city_name: Optional[str] = None
    county_name: Optional[str] = None
    province_name: Optional[str] = None
