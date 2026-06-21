#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CropsHarvestForecastInfo(AlipayModel):
    actual_date: Optional[str] = None
    addition_info: Optional[str] = None
    create_date: Optional[str] = None
    crop_code: Optional[str] = None
    estimate_harvest_time: Optional[str] = None
    is_harvest_time: Optional[str] = None
    maturity: Optional[str] = None
