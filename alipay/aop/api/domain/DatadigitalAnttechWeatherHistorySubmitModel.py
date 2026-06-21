#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.WeatherVariablesMark import WeatherVariablesMark
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DatadigitalAnttechWeatherHistorySubmitModel(AlipayModel):
    agreement_code: Optional[str] = None
    date_end: Optional[str] = None
    date_start: Optional[str] = None
    latitude: Optional[str] = None
    longitude: Optional[str] = None
    request_id: Optional[str] = None
    timezone: Optional[str] = None
    weather_variables_mark: Optional[WeatherVariablesMark] = None
