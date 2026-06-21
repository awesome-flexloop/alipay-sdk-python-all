#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEcoMycarParkingExitinfoSyncModel(AlipayModel):
    actual_amount: Optional[str] = None
    car_color: Optional[str] = None
    car_number: Optional[str] = None
    discount_amount: Optional[str] = None
    exit_id: Optional[str] = None
    is_encrypt_car_number: Optional[str] = None
    isv_url: Optional[str] = None
    order_amount: Optional[str] = None
    out_serial_no: Optional[str] = None
    out_time: Optional[str] = None
    parking_id: Optional[str] = None
    serial_no: Optional[str] = None
    space_number: Optional[str] = None
    store_id: Optional[str] = None
