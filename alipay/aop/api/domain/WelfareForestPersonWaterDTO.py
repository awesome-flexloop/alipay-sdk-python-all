#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class WelfareForestPersonWaterDTO(AlipayModel):
    user_water_count: Optional[str] = None
    user_water_placing: Optional[str] = None
    user_water_sum: Optional[str] = None
