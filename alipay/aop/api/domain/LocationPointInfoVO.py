#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class LocationPointInfoVO(AlipayModel):
    binding_card_id: Optional[str] = None
    community_id: Optional[str] = None
    floor_num: Optional[str] = None
    latitude: Optional[str] = None
    location_desc: Optional[str] = None
    location_name: Optional[str] = None
    location_point_id: Optional[str] = None
    location_type: Optional[str] = None
    longitude: Optional[str] = None
    muti_floor: Optional[str] = None
    out_location_point_id: Optional[str] = None
