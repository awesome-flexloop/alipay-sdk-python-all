#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class VehicleInfoDto(AlipayModel):
    brand_name: Optional[str] = None
    cert_hash: Optional[str] = None
    cert_result: Optional[str] = None
    cert_type: Optional[str] = None
    certification: Optional[str] = None
    city_code: Optional[str] = None
    city_name: Optional[str] = None
    engine_no: Optional[str] = None
    hash_type: Optional[str] = None
    miles: Optional[str] = None
    model_id: Optional[str] = None
    model_name: Optional[str] = None
    open_id: Optional[str] = None
    owner: Optional[str] = None
    plate_no: Optional[str] = None
    register_date: Optional[str] = None
    series_name: Optional[str] = None
    uid: Optional[str] = None
    use_type: Optional[str] = None
    vehicle_type: Optional[str] = None
    vin: Optional[str] = None
