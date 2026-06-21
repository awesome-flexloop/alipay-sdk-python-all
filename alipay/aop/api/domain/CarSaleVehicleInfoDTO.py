#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CarSaleVehicleInfoDTO(AlipayModel):
    brand_name: Optional[str] = None
    car_age: Optional[str] = None
    drive_distance_km: Optional[str] = None
    model_name: Optional[str] = None
    series_name: Optional[str] = None
