#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class VehicleDetailInfo(AlipayModel):
    car_code: Optional[str] = None
    car_image: Optional[str] = None
    car_label: Optional[str] = None
    car_level: Optional[str] = None
    car_model_id: Optional[str] = None
    lable: Optional[str] = None
    name: Optional[str] = None
    vehicle_color: Optional[str] = None
    vehicle_license: Optional[str] = None
    vehicle_make: Optional[str] = None
