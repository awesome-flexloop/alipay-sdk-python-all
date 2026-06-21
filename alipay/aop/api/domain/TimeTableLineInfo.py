#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.TimeInterval import TimeInterval
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TimeTableLineInfo(AlipayModel):
    customized_time_interval_list: Optional[List[TimeInterval]] = None
    direction: Optional[str] = None
    expect_trip_count: Optional[str] = None
    ext_param: Optional[str] = None
    line_id: Optional[str] = None
    line_key: Optional[str] = None
    max_time_interval: Optional[str] = None
    min_time_interval: Optional[str] = None
    service_end_time: Optional[str] = None
    service_start_time: Optional[str] = None
    time_span: Optional[str] = None
    vehicle_capacity: Optional[str] = None
