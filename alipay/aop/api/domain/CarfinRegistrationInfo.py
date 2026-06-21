#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CarfinRegistrationInfo(AlipayModel):
    acquisition_method: Optional[str] = None
    barcode: Optional[str] = None
    engine_no: Optional[str] = None
    fuel_type: Optional[str] = None
    issue_date: Optional[str] = None
    last_renewal_date: Optional[str] = None
    last_replacement_date: Optional[str] = None
    last_transfer_date: Optional[str] = None
    manufacture_date: Optional[str] = None
    mortgage_release_date: Optional[str] = None
    mortgage_status: Optional[str] = None
    owner: Optional[str] = None
    owner_identification_number: Optional[str] = None
    registration_authority: Optional[str] = None
    registration_date: Optional[str] = None
    transfer_count: Optional[str] = None
    use_type: Optional[str] = None
    vehicle_brand: Optional[str] = None
    vehicle_license: Optional[str] = None
    vehicle_model: Optional[str] = None
    vehicle_series: Optional[str] = None
    vehicle_type: Optional[str] = None
    vehicle_vin: Optional[str] = None
