#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayPcreditLoanCollateralCarModifyModel(AlipayModel):
    apply_no: Optional[str] = None
    car_brand_id: Optional[str] = None
    car_brand_name: Optional[str] = None
    car_color: Optional[str] = None
    car_engine_no: Optional[str] = None
    car_mileage: Optional[str] = None
    car_model_id: Optional[str] = None
    car_model_name: Optional[str] = None
    car_reg_date: Optional[str] = None
    car_series_id: Optional[str] = None
    car_series_name: Optional[str] = None
    car_vin: Optional[str] = None
    lic_plate_address: Optional[str] = None
    lic_plate_no: Optional[str] = None
    out_request_no: Optional[str] = None
