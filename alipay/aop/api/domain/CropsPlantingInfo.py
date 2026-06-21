#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CropsPlantingInfo(AlipayModel):
    actual_date: Optional[str] = None
    addition_info: Optional[str] = None
    crop_code: Optional[str] = None
    planting_area: Optional[str] = None
