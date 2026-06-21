#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ScheduleWorkItem(AlipayModel):
    all_miles: Optional[str] = None
    all_trip_cnt: Optional[str] = None
    chain_num: Optional[str] = None
    invalid_miles: Optional[str] = None
    invalid_trip_cnt: Optional[str] = None
    line_id: Optional[str] = None
    opt_type: Optional[str] = None
    shift_id: Optional[str] = None
    trip_chain: Optional[str] = None
    valid_miles: Optional[str] = None
    valid_trip_cnt: Optional[str] = None
    wait_time: Optional[str] = None
    work_endtime: Optional[str] = None
    work_id: Optional[str] = None
    work_starttime: Optional[str] = None
    work_time: Optional[str] = None
