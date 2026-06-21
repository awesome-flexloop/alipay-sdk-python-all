#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DriverCarInfo(AlipayModel):
    aggregate_code_flag: Optional[str] = None
    bind_time: Optional[str] = None
    car_brand: Optional[str] = None
    car_color: Optional[str] = None
    car_no: Optional[str] = None
    car_no_color: Optional[str] = None
    car_operation_no: Optional[str] = None
    car_type: Optional[str] = None
    cert_no: Optional[str] = None
    channel: Optional[str] = None
    city_code: Optional[str] = None
    city_name: Optional[str] = None
    company: Optional[str] = None
    driver_id: Optional[str] = None
    driver_name: Optional[str] = None
    driver_sex: Optional[str] = None
    driver_user_id: Optional[str] = None
    tele_no: Optional[str] = None
