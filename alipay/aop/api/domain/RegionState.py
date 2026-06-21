#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RegionState(AlipayModel):
    floor: Optional[str] = None
    left_max: Optional[str] = None
    left_min: Optional[str] = None
    left_push: Optional[str] = None
