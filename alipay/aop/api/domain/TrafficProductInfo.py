#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.ScenicExtInfo import ScenicExtInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TrafficProductInfo(AlipayModel):
    departure: Optional[str] = None
    departure_gate: Optional[str] = None
    destination: Optional[str] = None
    ext_info: Optional[ScenicExtInfo] = None
    latitude: Optional[str] = None
    longitude: Optional[str] = None
    route_name: Optional[str] = None
    route_no: Optional[str] = None
    seat_type: Optional[str] = None
    traffic_no: Optional[str] = None
    traffic_type: Optional[str] = None
