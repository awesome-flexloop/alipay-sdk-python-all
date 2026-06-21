#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TrafficAirticketOrderStopInfo(AlipayModel):
    stop_airport_code: Optional[str] = None
    stop_airport_name: Optional[str] = None
    stop_arr_time: Optional[str] = None
    stop_city_code: Optional[str] = None
    stop_city_name: Optional[str] = None
    stop_dep_time: Optional[str] = None
    stop_time: Optional[str] = None
