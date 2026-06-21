#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppIndustryRecruitAttendanceSyncModel(AlipayModel):
    attendance_type: Optional[str] = None
    clock_in_real_time: Optional[str] = None
    clock_in_status: Optional[str] = None
    clock_in_time: Optional[str] = None
    clock_out_real_time: Optional[str] = None
    clock_out_status: Optional[str] = None
    clock_out_time: Optional[str] = None
    out_apply_id: Optional[str] = None
    out_attendance_id: Optional[str] = None
    out_job_id: Optional[str] = None
    out_user_id: Optional[str] = None
    source: Optional[str] = None
