#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SportsRecordInfo(AlipayModel):
    accel_step_frequency: Optional[str] = None
    calorie: Optional[str] = None
    distance: Optional[str] = None
    duration: Optional[str] = None
    finish_face_verify_pass: Optional[str] = None
    finish_time: Optional[str] = None
    from_app_id: Optional[str] = None
    max_altitude: Optional[str] = None
    min_altitude: Optional[str] = None
    out_biz_code: Optional[str] = None
    plan_id: Optional[str] = None
    record_date: Optional[str] = None
    record_id: Optional[str] = None
    speed: Optional[str] = None
    sport_status: Optional[str] = None
    sport_type: Optional[str] = None
    start_face_verify_pass: Optional[str] = None
    start_time: Optional[str] = None
    step_count: Optional[str] = None
    step_frequency: Optional[str] = None
    step_info_valid: Optional[str] = None
    step_stride: Optional[str] = None
