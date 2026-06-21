#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class GPSLocationInfo(AlipayModel):
    accuracy: Optional[str] = None
    direction: Optional[str] = None
    height: Optional[str] = None
    latitude: Optional[str] = None
    longitude: Optional[str] = None
    speed: Optional[str] = None
