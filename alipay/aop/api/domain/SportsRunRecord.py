#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SportsRunRecord(AlipayModel):
    department_name: Optional[str] = None
    employee_no: Optional[str] = None
    end_time: Optional[str] = None
    gender: Optional[str] = None
    is_valid: Optional[str] = None
    is_valid_name: Optional[str] = None
    mark: Optional[str] = None
    name: Optional[str] = None
    record_id: Optional[str] = None
    run_distance: Optional[str] = None
    run_duration: Optional[str] = None
    run_speed: Optional[str] = None
    start_time: Optional[str] = None
    step_frequency: Optional[str] = None
