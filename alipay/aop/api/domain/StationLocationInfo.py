#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class StationLocationInfo(AlipayModel):
    lat: Optional[str] = None
    lon: Optional[str] = None
    name: Optional[str] = None
    nick_name: Optional[str] = None
    station_id: Optional[str] = None
