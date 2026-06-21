#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AgWeatherDisasterInfo(AlipayModel):
    actual_date: Optional[str] = None
    addition_info: Optional[str] = None
    forecast_date: Optional[str] = None
    high_temperature_index: Optional[str] = None
    high_temperature_level: Optional[str] = None
    low_temperature_index: Optional[str] = None
    low_temperature_level: Optional[str] = None
    rainstorm_index: Optional[str] = None
    rainstorm_level: Optional[str] = None
