#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CarInfo(AlipayModel):
    address: Optional[str] = None
    car_brand: Optional[str] = None
    car_brand_id: Optional[str] = None
    car_license: Optional[str] = None
    car_model_source: Optional[str] = None
    car_series: Optional[str] = None
    car_series_id: Optional[str] = None
    car_type: Optional[str] = None
    car_type_id: Optional[str] = None
    car_vin: Optional[str] = None
    engine_no: Optional[str] = None
    first_register_date: Optional[str] = None
    issue_date: Optional[str] = None
    owner: Optional[str] = None
