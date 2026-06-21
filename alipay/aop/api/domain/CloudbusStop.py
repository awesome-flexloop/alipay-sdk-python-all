#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CloudbusStop(AlipayModel):
    latitude: Optional[str] = None
    longitude: Optional[str] = None
    station_id: Optional[str] = None
    station_name: Optional[str] = None
    station_num: Optional[str] = None
    station_space: Optional[str] = None
    station_volume: Optional[str] = None
