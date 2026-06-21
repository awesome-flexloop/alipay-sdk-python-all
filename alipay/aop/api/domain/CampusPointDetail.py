#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CampusPointDetail(AlipayModel):
    address: Optional[str] = None
    aoi_id: Optional[str] = None
    campus_id: Optional[str] = None
    campus_name: Optional[str] = None
    city: Optional[str] = None
    city_code: Optional[str] = None
    dist: Optional[str] = None
    district: Optional[str] = None
    district_code: Optional[str] = None
    inst_id: Optional[str] = None
    inst_name: Optional[str] = None
    latitude: Optional[str] = None
    longitude: Optional[str] = None
    province: Optional[str] = None
    province_code: Optional[str] = None
