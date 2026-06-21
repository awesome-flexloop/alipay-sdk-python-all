#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ScenicInfo(AlipayModel):
    address: Optional[str] = None
    city_name: Optional[str] = None
    latitude: Optional[str] = None
    level: Optional[str] = None
    longitude: Optional[str] = None
    province_name: Optional[str] = None
    scenic_id: Optional[str] = None
    scenic_name: Optional[str] = None
    telephone: Optional[str] = None
