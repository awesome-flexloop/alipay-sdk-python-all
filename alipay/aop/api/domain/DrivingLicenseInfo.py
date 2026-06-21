#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DrivingLicenseInfo(AlipayModel):
    address: Optional[str] = None
    engine_number: Optional[str] = None
    file_path: Optional[str] = None
    issue_date: Optional[str] = None
    license_plate_number: Optional[str] = None
    registration_date: Optional[str] = None
    use_character: Optional[str] = None
    vehicle_brand_id: Optional[str] = None
    vehicle_brand_name: Optional[str] = None
    vehicle_model_id: Optional[str] = None
    vehicle_model_name: Optional[str] = None
    vehicle_owner: Optional[str] = None
    vehicle_series_id: Optional[str] = None
    vehicle_series_name: Optional[str] = None
    vehicle_type: Optional[str] = None
    vin_number: Optional[str] = None
