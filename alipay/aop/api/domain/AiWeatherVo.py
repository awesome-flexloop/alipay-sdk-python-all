#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AiWeatherVo(AlipayModel):
    aqi_quality: Optional[str] = None
    aqi_score: Optional[str] = None
    city_name: Optional[str] = None
    humidity: Optional[str] = None
    temperature: Optional[str] = None
    today_highest_temperature: Optional[str] = None
    today_lowest_temperature: Optional[str] = None
    weather: Optional[str] = None
    wind_direction: Optional[str] = None
    wind_evel: Optional[str] = None
