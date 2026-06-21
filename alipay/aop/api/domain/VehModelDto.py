#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class VehModelDto(AlipayModel):
    acid: Optional[str] = None
    body_type: Optional[str] = None
    brand_id: Optional[str] = None
    brand_logo_url: Optional[str] = None
    brand_name: Optional[str] = None
    car_type: Optional[str] = None
    cylinder_arrangement: Optional[str] = None
    cylinders_num: Optional[str] = None
    displacement: Optional[str] = None
    doors_num: Optional[str] = None
    drive_mode: Optional[str] = None
    emission_standard: Optional[str] = None
    fuel_injection: Optional[str] = None
    fuel_type: Optional[str] = None
    horsepower: Optional[str] = None
    intake: Optional[str] = None
    manufacturer_id: Optional[str] = None
    manufacturer_name: Optional[str] = None
    power_kw: Optional[str] = None
    power_rpm: Optional[str] = None
    price: Optional[str] = None
    sale_name: Optional[str] = None
    sale_years: Optional[str] = None
    seat_num: Optional[str] = None
    series_id: Optional[str] = None
    series_image_url: Optional[str] = None
    series_name: Optional[str] = None
    show_name: Optional[str] = None
    torque_nm: Optional[str] = None
    torque_rpm: Optional[str] = None
    transmission: Optional[str] = None
    transmission_type: Optional[str] = None
    vehicle_size: Optional[str] = None
    vehicle_type: Optional[str] = None
