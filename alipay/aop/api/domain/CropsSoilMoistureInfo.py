#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CropsSoilMoistureInfo(AlipayModel):
    actual_date: Optional[str] = None
    addition_info: Optional[str] = None
    crop_code: Optional[str] = None
    forecast_date: Optional[str] = None
    risk_index: Optional[str] = None
    risk_level: Optional[str] = None
