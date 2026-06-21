#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InsOpenVehicleDTO(AlipayModel):
    vehicle_brand: Optional[str] = None
    vehicle_frame_no: Optional[str] = None
    vehicle_no: Optional[str] = None
    vehicle_registration: Optional[str] = None
    vehicle_type: Optional[str] = None
