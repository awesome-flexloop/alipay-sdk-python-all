#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ParkingOutScene(AlipayModel):
    car_number: Optional[str] = None
    fee: Optional[str] = None
    out_time: Optional[str] = None
    parking_id: Optional[str] = None
    parking_name: Optional[str] = None
