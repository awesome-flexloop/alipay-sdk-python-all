#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class XhExpressPostInfo(AlipayModel):
    address: Optional[str] = None
    area: Optional[str] = None
    area_code: Optional[str] = None
    city: Optional[str] = None
    city_code: Optional[str] = None
    name: Optional[str] = None
    phone: Optional[str] = None
    province: Optional[str] = None
    province_code: Optional[str] = None
