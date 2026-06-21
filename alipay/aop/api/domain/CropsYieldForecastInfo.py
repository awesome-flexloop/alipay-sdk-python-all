#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CropsYieldForecastInfo(AlipayModel):
    actual_date: Optional[str] = None
    actual_year: Optional[str] = None
    addition_info: Optional[str] = None
    crop_code: Optional[str] = None
    per_unit_yield: Optional[str] = None
    total_yield: Optional[str] = None
