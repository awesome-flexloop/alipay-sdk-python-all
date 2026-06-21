#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ApprovalItinerary(AlipayModel):
    arr_city: Optional[str] = None
    arr_city_code: Optional[str] = None
    dep_city: Optional[str] = None
    dep_city_code: Optional[str] = None
    end_time: Optional[str] = None
    itinerary_id: Optional[str] = None
    start_time: Optional[str] = None
    traffic_type: Optional[str] = None
    trip_way: Optional[str] = None
