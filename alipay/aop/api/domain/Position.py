#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class Position(AlipayModel):
    city_code: Optional[str] = None
    device_id: Optional[str] = None
    device_type: Optional[str] = None
    scene: Optional[str] = None
    station_code: Optional[str] = None
    station_level: Optional[str] = None
