#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.RestTime import RestTime
from alipay.aop.api.domain.WorkPattern import WorkPattern
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceTransportIntelligentizeWorkscheduleCreateModel(AlipayModel):
    city_code: Optional[str] = None
    corp_id: Optional[str] = None
    down_first_station_capacity: Optional[str] = None
    ext_param: Optional[str] = None
    line_key: Optional[str] = None
    request_id: Optional[str] = None
    rest_time_list: Optional[List[RestTime]] = None
    service_task_name: Optional[str] = None
    timetable_direction: Optional[str] = None
    trip_break_time: Optional[str] = None
    up_first_station_capacity: Optional[str] = None
    work_pattern_list: Optional[List[WorkPattern]] = None
    work_schedule_mode: Optional[str] = None
