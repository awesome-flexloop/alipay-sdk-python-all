#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class StationInfo(AlipayModel):
    ext_param: Optional[str] = None
    latitude: Optional[str] = None
    longitude: Optional[str] = None
    station_distance: Optional[str] = None
    station_id: Optional[str] = None
    station_index: Optional[str] = None
    station_name: Optional[str] = None
    station_volume: Optional[str] = None
