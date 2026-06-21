#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class WeatherVariables(AlipayModel):
    apparent_temperature: Optional[str] = None
    cloud_cover: Optional[str] = None
    cloud_cover_high: Optional[str] = None
    cloud_cover_low: Optional[str] = None
    cloud_cover_mid: Optional[str] = None
    dew_point_2_m: Optional[str] = None
    dew_point_2m: Optional[str] = None
    diffuse_radiation: Optional[str] = None
    diffuse_radiation_instant: Optional[str] = None
    direct_normal_irradiance: Optional[str] = None
    direct_normal_irradiance_instant: Optional[str] = None
    direct_radiation: Optional[str] = None
    direct_radiation_instant: Optional[str] = None
    precipitation: Optional[str] = None
    precipitation_probability: Optional[str] = None
    pressure_msl: Optional[str] = None
    rain: Optional[str] = None
    relative_humidity_2_m: Optional[str] = None
    relative_humidity_2m: Optional[str] = None
    shortwave_radiation: Optional[str] = None
    shortwave_radiation_instant: Optional[str] = None
    snowfall: Optional[str] = None
    surface_pressure: Optional[str] = None
    temperature_2_m: Optional[str] = None
    temperature_2m: Optional[str] = None
    variable_date: Optional[str] = None
    weather_code: Optional[str] = None
    wind_direction_10_m: Optional[str] = None
    wind_direction_10m: Optional[str] = None
    wind_direction_120_m: Optional[str] = None
    wind_direction_120m: Optional[str] = None
    wind_direction_180_m: Optional[str] = None
    wind_direction_80_m: Optional[str] = None
    wind_direction_80m: Optional[str] = None
    wind_speed_10_m: Optional[str] = None
    wind_speed_10m: Optional[str] = None
    wind_speed_120_m: Optional[str] = None
    wind_speed_120m: Optional[str] = None
    wind_speed_180_m: Optional[str] = None
    wind_speed_80_m: Optional[str] = None
    wind_speed_80m: Optional[str] = None
