#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AgWeatherDisasterHistory(AlipayModel):
    create_date: Optional[str] = None
    high_temperature_days: Optional[str] = None
    high_temperature_level: Optional[str] = None
    low_temperature_days: Optional[str] = None
    low_temperature_level: Optional[str] = None
    rainstorm_days: Optional[str] = None
    rainstorm_level: Optional[str] = None
    update_date: Optional[str] = None
