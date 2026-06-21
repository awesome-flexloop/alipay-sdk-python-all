#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class VehicleLocationInfo(AlipayModel):
    car_code: Optional[str] = None
    car_level: Optional[str] = None
    lat: Optional[str] = None
    lon: Optional[str] = None
    vehicle_license: Optional[str] = None
    vehicle_model_id: Optional[str] = None
