#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AgWeatherDisasterInfo import AgWeatherDisasterInfo
from alipay.aop.api.domain.AgWeatherForecastInfo import AgWeatherForecastInfo
from alipay.aop.api.domain.CropsGrowthInfo import CropsGrowthInfo
from alipay.aop.api.domain.CropsHarvestForecastInfo import CropsHarvestForecastInfo
from alipay.aop.api.domain.CropsHarvestProgressInfo import CropsHarvestProgressInfo
from alipay.aop.api.domain.CropsPlantingInfo import CropsPlantingInfo
from alipay.aop.api.domain.CropsSoilMoistureInfo import CropsSoilMoistureInfo
from alipay.aop.api.domain.CropsYieldForecastInfo import CropsYieldForecastInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CropsComplexInfo(AlipayModel):
    crops: Optional[str] = None
    growth_info: Optional[List[CropsGrowthInfo]] = None
    harvest_forecast_info: Optional[List[CropsHarvestForecastInfo]] = None
    harvest_progress_info: Optional[List[CropsHarvestProgressInfo]] = None
    planting_info: Optional[List[CropsPlantingInfo]] = None
    plot_area: Optional[str] = None
    region_code: Optional[str] = None
    soil_moisture_info: Optional[List[CropsSoilMoistureInfo]] = None
    update_date: Optional[str] = None
    weather_disaster_info: Optional[AgWeatherDisasterInfo] = None
    weather_forecast_info: Optional[AgWeatherForecastInfo] = None
    yield_forecast_info: Optional[List[CropsYieldForecastInfo]] = None
