#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppEbppTaskElectricityPublishModel(AlipayModel):
    active_end_time: Optional[str] = None
    active_start_time: Optional[str] = None
    have_reward: Optional[str] = None
    is_test: Optional[str] = None
    out_task_id: Optional[str] = None
    rule_info: Optional[str] = None
    task_active_data: Optional[str] = None
    task_active_range: Optional[str] = None
    task_active_target: Optional[str] = None
    task_event_no: Optional[str] = None
    task_join_limit_time: Optional[str] = None
    task_province_code: Optional[str] = None
    task_response_level: Optional[str] = None
    task_type: Optional[str] = None
    tempreture_active_data: Optional[str] = None
