#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TaskDetailInfo(AlipayModel):
    applied_point: Optional[str] = None
    indicator_point_map: Optional[str] = None
    point_status: Optional[str] = None
    task_code: Optional[str] = None
    task_current_indicator: Optional[str] = None
    task_desc: Optional[str] = None
    task_end_time: Optional[str] = None
    task_icon_url: Optional[str] = None
    task_introduction_url: Optional[str] = None
    task_name: Optional[str] = None
    task_start_time: Optional[str] = None
    task_status: Optional[str] = None
    task_target_indicator: Optional[str] = None
