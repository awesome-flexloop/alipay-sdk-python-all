#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CarResponse(AlipayModel):
    car_brand: Optional[str] = None
    plate_no: Optional[str] = None
    vehicle_type: Optional[str] = None
    vin: Optional[str] = None
