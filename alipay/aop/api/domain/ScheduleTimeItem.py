#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ScheduleTimeItem(AlipayModel):
    departure_time_list: Optional[str] = None
    direction: Optional[str] = None
    line_id: Optional[str] = None
    occu_rate_sts: Optional[str] = None
    trip_cnt: Optional[str] = None
    wait_bus_sts: Optional[str] = None
    wait_time_sts: Optional[str] = None
