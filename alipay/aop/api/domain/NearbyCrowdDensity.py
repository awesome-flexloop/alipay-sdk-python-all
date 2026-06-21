#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class NearbyCrowdDensity(AlipayModel):
    crowd_density: Optional[str] = None
    geohash: Optional[str] = None
