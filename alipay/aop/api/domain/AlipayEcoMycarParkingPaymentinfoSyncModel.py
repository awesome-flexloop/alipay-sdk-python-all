#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEcoMycarParkingPaymentinfoSyncModel(AlipayModel):
    car_number: Optional[str] = None
    isv_url: Optional[str] = None
    out_serial_no: Optional[str] = None
    parking_id: Optional[str] = None
    payment_free_minutes: Optional[str] = None
    payment_time: Optional[str] = None
    serial_no: Optional[str] = None
