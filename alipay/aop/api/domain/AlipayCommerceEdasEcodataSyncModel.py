#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.LocationData import LocationData
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceEdasEcodataSyncModel(AlipayModel):
    data_scene_code: Optional[str] = None
    industry_id: Optional[str] = None
    inst_id: Optional[str] = None
    location_data: Optional[LocationData] = None
    merchant_id: Optional[str] = None
