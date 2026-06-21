#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.VehicleInfo import VehicleInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class Car(AlipayModel):
    car_engine_no: Optional[str] = None
    car_frame_no: Optional[str] = None
    car_model_code: Optional[str] = None
    car_no: Optional[str] = None
    data_source: Optional[str] = None
    first_register_date: Optional[str] = None
    is_new: Optional[str] = None
    license_address: Optional[str] = None
    loan_flag: Optional[str] = None
    seat_number: Optional[str] = None
    transfer_car: Optional[str] = None
    transfer_date: Optional[str] = None
    vehicle_info: Optional[VehicleInfo] = None
    vehicle_info_list: Optional[List[VehicleInfo]] = None
    vehicle_type: Optional[str] = None
