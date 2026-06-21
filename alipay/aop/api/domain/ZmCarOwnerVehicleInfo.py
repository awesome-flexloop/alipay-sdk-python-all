#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZmCarOwnerVehicleInfo(AlipayModel):
    license_plate_number: Optional[str] = None
    vehicle_belong_owner: Optional[str] = None
    vehicle_brand: Optional[str] = None
    vehicle_engine_no: Optional[str] = None
    vehicle_register_date: Optional[str] = None
    vehicle_type: Optional[str] = None
    vehicle_usage: Optional[str] = None
    vehicle_vin: Optional[str] = None
    verification_level: Optional[str] = None
