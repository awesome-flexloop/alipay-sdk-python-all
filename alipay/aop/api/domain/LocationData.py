#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class LocationData(AlipayModel):
    crowding_level: Optional[str] = None
    location_id: Optional[str] = None
    location_name: Optional[str] = None
    location_type: Optional[str] = None
    max_capacity: Optional[str] = None
    visitor_day_count: Optional[str] = None
    visitor_real_count: Optional[str] = None
    visitor_real_time: Optional[str] = None
