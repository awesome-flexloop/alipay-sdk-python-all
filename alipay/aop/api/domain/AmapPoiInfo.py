#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AmapPoiInfo(AlipayModel):
    area_code: Optional[str] = None
    latitude: Optional[str] = None
    longitude: Optional[str] = None
    poi_address: Optional[str] = None
    poi_code: Optional[str] = None
    poi_name: Optional[str] = None
    type_code: Optional[str] = None
    type_name: Optional[str] = None
