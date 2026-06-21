#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MaintainVehicleInfo(AlipayModel):
    bg_url: Optional[str] = None
    engine_no: Optional[str] = None
    engine_type: Optional[str] = None
    manufacturer: Optional[str] = None
    model_id: Optional[str] = None
    production_year: Optional[str] = None
    swept_volume: Optional[str] = None
    vi_brand_logo: Optional[str] = None
    vi_brand_name: Optional[str] = None
    vi_city_id: Optional[str] = None
    vi_city_name: Optional[str] = None
    vi_logo_url: Optional[str] = None
    vi_mileage: Optional[str] = None
    vi_model_name: Optional[str] = None
    vi_number: Optional[str] = None
    vi_series_name: Optional[str] = None
    vi_start_time: Optional[str] = None
    vi_style_name: Optional[str] = None
    vi_vin: Optional[str] = None
    vl_start_time: Optional[str] = None
