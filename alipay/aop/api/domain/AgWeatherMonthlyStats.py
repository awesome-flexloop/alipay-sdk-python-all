#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AgWeatherMonthlyStats(AlipayModel):
    acc_precipitation_anomaly: Optional[str] = None
    acc_precipitation_month: Optional[str] = None
    acc_precipitation_year: Optional[str] = None
    avg_temperature_anomaly: Optional[str] = None
    avg_temperature_month: Optional[str] = None
    avg_temperature_year: Optional[str] = None
    create_date: Optional[str] = None
    soil_moisture_anomaly: Optional[str] = None
    soil_moisture_month: Optional[str] = None
    soil_moisture_year: Optional[str] = None
    update_date: Optional[str] = None
    wind_speed_anomaly: Optional[str] = None
    wind_speed_month: Optional[str] = None
    wind_speed_year: Optional[str] = None
