#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class LocationInfo(AlipayModel):
    latitude: Optional[str] = None
    longitude: Optional[str] = None
    region_code: Optional[str] = None
