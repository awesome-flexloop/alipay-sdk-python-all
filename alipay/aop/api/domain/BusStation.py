#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BusStation(AlipayModel):
    address: Optional[str] = None
    city_id: Optional[str] = None
    city_name: Optional[str] = None
    county_id: Optional[str] = None
    county_name: Optional[str] = None
    gaode_poiid: Optional[str] = None
    lat: Optional[str] = None
    lng: Optional[str] = None
    name: Optional[str] = None
    station_id: Optional[str] = None
    station_type: Optional[str] = None
