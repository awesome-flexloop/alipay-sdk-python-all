#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AdressInfo(AlipayModel):
    city_id: Optional[str] = None
    district_id: Optional[str] = None
    poi_id: Optional[str] = None
    province_id: Optional[str] = None
