#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.WeatherVariablesMark import WeatherVariablesMark
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DatadigitalAnttechWeatherFutureSubmitModel(AlipayModel):
    agreement_code: Optional[str] = None
    forecast_days: Optional[str] = None
    latitude: Optional[str] = None
    longitude: Optional[str] = None
    past_days: Optional[str] = None
    request_id: Optional[str] = None
    timezone: Optional[str] = None
    weather_variables_mark: Optional[WeatherVariablesMark] = None
