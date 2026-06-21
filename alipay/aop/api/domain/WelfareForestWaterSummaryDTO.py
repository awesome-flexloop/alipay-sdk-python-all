#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class WelfareForestWaterSummaryDTO(AlipayModel):
    plant_sum: Optional[str] = None
    water_count: Optional[str] = None
    water_people_count: Optional[str] = None
    water_sum: Optional[str] = None
