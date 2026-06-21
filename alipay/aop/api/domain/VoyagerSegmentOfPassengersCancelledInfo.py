#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class VoyagerSegmentOfPassengersCancelledInfo(AlipayModel):
    arrive_city_code: Optional[str] = None
    depart_city_code: Optional[str] = None
    depart_time: Optional[str] = None
    flight_no: Optional[str] = None
    passenger_name: Optional[str] = None
