#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class WeatherInfo(AlipayModel):
    addition_info: Optional[str] = None
    forecast_date: Optional[str] = None
    precipitation: Optional[str] = None
    radiation: Optional[str] = None
    temperature: Optional[str] = None
    wind_speed: Optional[str] = None
