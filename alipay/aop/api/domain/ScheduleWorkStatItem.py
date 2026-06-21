#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ScheduleWorkStatItem(AlipayModel):
    all_miles_sts: Optional[str] = None
    all_trip_sts: Optional[str] = None
    down_chain_cnt: Optional[str] = None
    invalid_miles_sts: Optional[str] = None
    invalid_trip_sts: Optional[str] = None
    line_id: Optional[str] = None
    opt_type: Optional[str] = None
    up_chain_cnt: Optional[str] = None
    valid_miles_sts: Optional[str] = None
    valid_trip_sts: Optional[str] = None
    wait_time_sts: Optional[str] = None
    work_time_sts: Optional[str] = None
