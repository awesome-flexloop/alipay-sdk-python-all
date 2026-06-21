#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEcoMycarParkingOvertimecharginginfoSyncModel(AlipayModel):
    car_number: Optional[str] = None
    isv_url: Optional[str] = None
    parking_id: Optional[str] = None
    serial_no: Optional[str] = None
