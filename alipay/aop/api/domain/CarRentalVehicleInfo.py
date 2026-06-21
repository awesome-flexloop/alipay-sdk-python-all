#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CarRentalVehicleInfo(AlipayModel):
    car_no: Optional[str] = None
    vehicle_capacity: Optional[str] = None
    vehicle_color: Optional[str] = None
    vehicle_models: Optional[str] = None
    vehicle_number: Optional[str] = None
    vehicle_operation_type: Optional[str] = None
    vehicle_seats: Optional[str] = None
    vehicle_type: Optional[str] = None
