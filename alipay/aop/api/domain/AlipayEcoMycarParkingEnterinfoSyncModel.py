#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEcoMycarParkingEnterinfoSyncModel(AlipayModel):
    agreement_query: Optional[str] = None
    car_color: Optional[str] = None
    car_number: Optional[str] = None
    entrance_id: Optional[str] = None
    free_minutes: Optional[str] = None
    in_time: Optional[str] = None
    is_encrypt_car_number: Optional[str] = None
    isv_url: Optional[str] = None
    out_serial_no: Optional[str] = None
    parking_id: Optional[str] = None
    space_number: Optional[str] = None
    store_id: Optional[str] = None
