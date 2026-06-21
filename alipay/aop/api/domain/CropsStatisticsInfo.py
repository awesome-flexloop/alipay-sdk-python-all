#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CropsStatisticsInfo(AlipayModel):
    addition_info: Optional[str] = None
    crop_code: Optional[str] = None
    drought_risk_plot_count: Optional[str] = None
    estimate_harvest_time_max: Optional[str] = None
    estimate_harvest_time_min: Optional[str] = None
    growth_general_area_sum: Optional[str] = None
    growth_general_plot_count: Optional[str] = None
    growth_stronger_area_sum: Optional[str] = None
    growth_stronger_plot_count: Optional[str] = None
    growth_strongest_area_sum: Optional[str] = None
    growth_strongest_plot_count: Optional[str] = None
    growth_weaker_area_sum: Optional[str] = None
    growth_weaker_plot_count: Optional[str] = None
    growth_weakest_area_sum: Optional[str] = None
    growth_weakest_plot_count: Optional[str] = None
    harvest_progress_value: Optional[str] = None
    harvested_area_sum: Optional[str] = None
    high_temp_risk_plot_count: Optional[str] = None
    low_temp_risk_plot_count: Optional[str] = None
    maturity_plot_count: Optional[str] = None
    not_harvested_area_sum: Optional[str] = None
    planting_area_sum: Optional[str] = None
    plot_area_sum: Optional[str] = None
    plot_count: Optional[str] = None
    rainstorm_risk_plot_count: Optional[str] = None
    region_codes: Optional[str] = None
    soil_moisture_risk_plot_count: Optional[str] = None
    total_area_sum: Optional[str] = None
    total_yield_sum: Optional[str] = None
