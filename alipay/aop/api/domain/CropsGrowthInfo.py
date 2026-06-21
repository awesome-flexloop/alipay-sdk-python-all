#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CropsGrowthInfo(AlipayModel):
    actual_date: Optional[str] = None
    addition_info: Optional[str] = None
    crop_code: Optional[str] = None
    general_area: Optional[str] = None
    strength: Optional[str] = None
    stronger_area: Optional[str] = None
    strongest_area: Optional[str] = None
    warn: Optional[str] = None
    weaker_area: Optional[str] = None
    weakest_area: Optional[str] = None
